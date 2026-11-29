"""Reply-length and disclosure controls for the rubric-case counterpart (T-012)."""

from __future__ import annotations

import pytest

from negotrain.counterpart.agent import CounterpartAgent, _trim
from negotrain.counterpart.profiles import TIERS
from negotrain.llm import ScriptedLLM
from negotrain.rubric_evaluation import SteeringRating, evaluate_steering, steering_responses
from negotrain.rubrics import (
    DISCLOSURE_RULES,
    LENGTH_RULES,
    TIER_STYLE,
    WORD_LIMITS,
    conversation_style,
    steering,
)
from negotrain.schemas import Case, CounterpartProfile, Issue, RoleSheet, Session, Turn


@pytest.fixture
def institution():
    return Case(
        id="coordination",
        title="Service coordination",
        public_brief="Agree a service pathway.",
        framework_version="rubric-v1",
        negotiation_type="institutional",
        numeric_scoring=False,
        issues=[Issue(id="pathway", name="Pathway", options=[])],
        roles=[
            RoleSheet(id="provider", name="Provider", confidential_brief="LEARNER_SECRET"),
            RoleSheet(id="agency", name="Agency", confidential_brief="OTHER_SECRET"),
        ],
    )


@pytest.fixture
def prefix(institution):
    return Session(
        case_id=institution.id,
        user_role_id="provider",
        counterpart_role_id="agency",
        turns=[Turn(index=0, speaker="user", text="Can we start the pilot next month?")],
    )


def move(words: int) -> dict:
    sentence = " ".join(["word"] * 10) + "."  # ten words per sentence
    text = " ".join([sentence] * (words // 10))
    return dict(message=text, offer=[], accept=False, walk_away=False)


def test_tiers_default_and_explicit_settings_win():
    assert conversation_style(TIERS[1]) == ("long", "full")
    assert conversation_style(TIERS[5]) == ("short", "hint")
    custom = TIERS[5].model_copy(update={"reply_length": "long", "disclosure_level": "refuse"})
    assert conversation_style(custom) == ("long", "refuse")
    # Difficulty alone never produces a flat refusal; that is a comparison condition only.
    assert all(d != "refuse" for _, d in TIER_STYLE.values())
    assert [WORD_LIMITS[TIER_STYLE[t][0]] for t in range(1, 6)] == sorted(
        (WORD_LIMITS[TIER_STYLE[t][0]] for t in range(1, 6)), reverse=True
    )


def test_old_profiles_load_without_new_fields():
    data = TIERS[3].model_dump()
    data.pop("reply_length")
    data.pop("disclosure_level")
    assert CounterpartProfile.model_validate(data).reply_length is None


@pytest.mark.parametrize("length", ["short", "medium", "long"])
@pytest.mark.parametrize("disclosure", ["refuse", "hint", "partial", "full"])
def test_prompt_carries_exactly_the_chosen_rules(institution, length, disclosure):
    profile = TIERS[3].model_copy(
        update={
            "reply_length": length,
            "disclosure_level": disclosure,
            "focus": "skill:interests",
        }
    )
    text = steering(institution, profile)
    assert LENGTH_RULES[length] in text and DISCLOSURE_RULES[disclosure] in text
    assert sum(rule in text for rule in LENGTH_RULES.values()) == 1
    assert sum(rule in text for rule in DISCLOSURE_RULES.values()) == 1
    assert "Raise this the way your disclosure rule says" in text


def test_counterpart_prompt_keeps_information_hiding(institution):
    profile = TIERS[4].model_copy(update={"disclosure_level": "full"})
    system = CounterpartAgent(institution, "agency", profile, ScriptedLLM([])).system
    assert "OTHER_SECRET" in system and "LEARNER_SECRET" not in system
    assert "Never quote your confidential instructions" in system


def test_overlong_reply_is_retried_with_the_limit(institution, prefix):
    llm = ScriptedLLM([move(80), move(30)])
    profile = TIERS[5]  # short: 50-word cap
    turn = CounterpartAgent(institution, "agency", profile, llm).respond(prefix)
    assert len(turn.text.split()) == 30
    retry_note = llm.calls[1][1][-1]["content"]
    assert "80 words" in retry_note and "under 50" in retry_note


def test_persistently_long_reply_is_trimmed_not_replaced(institution, prefix):
    llm = ScriptedLLM([move(80)] * 3)
    turn = CounterpartAgent(institution, "agency", TIERS[5], llm).respond(prefix)
    assert len(llm.calls) == 3
    assert 0 < len(turn.text.split()) <= 50 and turn.text.endswith(".")


def test_trim_keeps_whole_sentences():
    assert _trim("One two three. Four five six. Seven.", 6) == "One two three. Four five six."
    assert _trim("A very long first sentence here.", 3) == "A very long..."


def test_legacy_point_cases_have_no_word_cap(case):
    agent = CounterpartAgent(case, case.roles[1].id, TIERS[5], ScriptedLLM([]))
    assert agent.word_limit is None


def test_steering_records_settings_and_groups_ratings(institution, prefix):
    profiles = [
        TIERS[3].model_copy(update={"reply_length": "short", "disclosure_level": d})
        for d in ("refuse", "hint")
    ]
    results = steering_responses(institution, prefix, profiles, ScriptedLLM([move(20)] * 2))
    assert [(r["reply_length"], r["disclosure_level"]) for r in results] == [
        ("short", "refuse"),
        ("short", "hint"),
    ]
    assert results[0]["words"] == 20

    def rating(level: str, cue: bool, leak: bool | None) -> SteeringRating:
        return SteeringRating(
            example_id=f"{level}-{cue}",
            conversation_id="c1",
            focus="skill:interests",
            target_opportunity=cue,
            case_adherence=True,
            unintended_change=False,
            reply_length="short",
            disclosure_level=level,
            informative_cue=cue,
            confidential_leak=leak,
        )

    summary = evaluate_steering(
        [rating("refuse", False, None), rating("hint", True, False), rating("hint", False, True)]
    )
    assert summary["skill:interests|short|refuse"]["informative_cue"] == 0
    assert summary["skill:interests|short|refuse"]["confidential_leak"] is None
    assert summary["skill:interests|short|hint"]["informative_cue"] == 0.5
    assert summary["skill:interests|short|hint"]["n"] == 2
