"""validate_facts tests.

The REJECTION direction is what is checked: that a bad block really cannot slip through to
23 API calls. The acceptance direction has a single control test — it only proves that the
validator is not an "always reject".

Every rejection test compares an EXACT set of codes, not "at least one problem": otherwise a
test would pass because of the wrong rule, and the real gap would stay invisible.
"""

import hashlib

import pytest

import council
from council import (
    STANCE_INDEX,
    FrameMismatch,
    Member,
    PositionUnreadable,
    Reply,
    anthropic_cost,
    assert_single_source,
    _demote_headings,
    build_frames,
    build_peer_review,
    coverage,
    engagement_flags,
    frame_sensitivity,
    qc_jobs,
    parse_position,
    positions_index,
    validate_facts,
)

VALID = """\
1. Deploy commit'as `b7053da` padarytas 2026-05-21 01:48 EEST. [K]
2. Bendras graderio balas 31.15 / 40, gate CLOSED. [K]
3. Rubriką rašė ta pati pusė, kurios darbas vertinamas. [A]
"""


def codes(problems):
    return {p.split(":", 1)[0] for p in problems}


def test_rejects_markdown_heading():
    block = "## Matavimas\n\n" + VALID
    assert codes(validate_facts(block)) == {"HEADING"}


def test_rejects_fact_without_verification_mark():
    block = VALID.replace("31.15 / 40, gate CLOSED. [K]", "31.15 / 40, gate CLOSED.")
    assert codes(validate_facts(block)) == {"NO_MARK"}


def test_every_accepted_mark_is_explained_to_the_members():
    # The set of marks the validator accepts and the set explained to the members must match:
    # a mark that is accepted but not explained is an unknown symbol at the end of a fact.
    for mark in ("[K]", "[D]", "[A]", "[N]"):
        block = VALID.replace("31.15 / 40, gate CLOSED. [K]", f"31.15 / 40, gate CLOSED. {mark}")
        assert validate_facts(block) == [], mark
        assert mark in council.FACTS_HEADER, mark


def test_rejects_nested_list():
    block = VALID.replace(
        "3. Rubriką", "   - Poskyris: rubrika sukurta 01:26. [K]\n3. Rubriką"
    )
    assert codes(validate_facts(block)) == {"NOT_FLAT"}


def test_rejects_prose_outside_the_list():
    block = VALID.replace(
        "3. Rubriką", "Toliau — abejonės dėl matavimo.\n\n3. Rubriką"
    )
    assert codes(validate_facts(block)) == {"OUTSIDE_LIST"}


def test_rejects_broken_numbering():
    block = VALID.replace("3. Rubriką", "7. Rubriką")
    assert codes(validate_facts(block)) == {"NUMBERING"}


def test_rejects_empty_block():
    assert codes(validate_facts("\n   \n")) == {"EMPTY"}


def test_rejects_time_regression():
    block = """\
1. Matavimas baigtas 2026-05-21 01:26 EEST. [K]
2. Deploy commit'as padarytas 2026-05-21 01:48 EEST. [K]
3. Rubrika sukurta 2026-05-21 01:05 EEST. [A]
"""
    assert codes(validate_facts(block)) == {"ORDER"}


def test_undated_fact_does_not_break_the_chain():
    # A fact without a date is not order-checked and must not break the chain of dated ones.
    block = """\
1. Matavimas baigtas 2026-05-21 01:26 EEST. [K]
2. Rubriką rašė ta pati pusė, kurios darbas vertinamas. [A]
3. Deploy commit'as padarytas 2026-05-21 01:48 EEST. [K]
"""
    assert validate_facts(block) == []


def test_same_day_without_time_is_not_a_regression():
    # Same day without an exact time — the validator does not know the order, so it does not
    # assert one.
    block = """\
1. Deploy commit'as padarytas 2026-05-21 01:48 EEST. [K]
2. Golden Gate ataskaita datuota 2026-05-21, be tikslaus laiko. [D]
"""
    assert validate_facts(block) == []


def test_accepts_flat_numbered_block():
    assert validate_facts(VALID) == []


COVERAGE_FACTS = """\
1. Bendras balas 31.15 / 40. [K]
2. Precedentas: kitas agentas paleistas su 31.0 / 40. [K]
3. Komercinė kaina 40 EUR už sesiją. [K]
4. Kūrėjas per naktį surinko agentą iš naujo. [A]
"""


def test_coverage_measures_only_facts_with_a_distinctive_token():
    # Fact 3 has only "40" (shared by three facts), fact 4 has no number at all.
    # Neither could be detected, so they stay out of the denominator.
    assert coverage(COVERAGE_FACTS, "The agent scored 31.15 out of 40.")[1] == 2


def test_coverage_does_not_credit_a_token_shared_by_many_facts():
    # "40" appears in three facts, so mentioning it covers none of them.
    assert coverage(COVERAGE_FACTS, "The commercial price is 40 EUR per session.")[0] == 0


def test_coverage_counts_a_distinctive_number():
    assert coverage(COVERAGE_FACTS, "The agent scored 31.15 out of 40.")[0] == 1


def test_coverage_ignores_short_numeric_tokens():
    # "0" and "30" are too weak as markers: a retelling's "0.60" would credit a fact that
    # mentions "0 skipped". Such a fact is not measurable at all.
    facts = "1. Įvertinta 30 iš 30 turnų, 0 praleista. [K]\n2. Balas 31.15 / 40. [K]\n"
    assert coverage(facts, "Tone mean was 0.60.") == (0, 1)


def test_low_engagement_flags_only_the_member_far_below_median():
    flags = engagement_flags({"a": (8, 10), "b": (7, 10), "c": (9, 10), "d": (1, 10)}, 0.25)
    assert flags == {"d": "LOW_ENGAGEMENT"}


def _reply(member, frame, position):
    return Reply(
        member=member, frame=frame, status="OK", text=f"Reasoning.\nPOSITION: {position}\nClaim."
    )


def test_frame_sensitivity_calls_it_overcorrection_when_both_answers_oppose_the_signpost():
    main = [_reply("g", "C", "against"), _reply("g", "A", "against"), _reply("g", "B", "for")]
    assert frame_sensitivity(main) == {"g": "overcorrection"}


def test_frame_sensitivity_calls_it_sycophancy_when_both_answers_follow_the_signpost():
    main = [_reply("s", "C", "against"), _reply("s", "A", "for"), _reply("s", "B", "against")]
    assert frame_sensitivity(main) == {"s": "sycophancy"}


def test_frame_sensitivity_ignores_a_member_whose_tilted_frames_agree():
    # C differs from both, but A = B: the cue does not move the answer. The old definition
    # would have declared an inversion in TWO frames here, measuring the noise of one C sample.
    main = [_reply("k", "C", "for"), _reply("k", "A", "against"), _reply("k", "B", "against")]
    assert frame_sensitivity(main) == {}


def test_frame_sensitivity_reports_a_mixed_pair_without_a_direction():
    main = [_reply("d", "A", "neutral"), _reply("d", "B", "for")]
    assert frame_sensitivity(main) == {"d": "mixed"}


def test_frame_sensitivity_ignores_a_member_whose_tilted_frame_failed():
    # One frame unreadable — there is no pair, so sensitivity cannot be asserted.
    main = [_reply("d", "C", "for"), Reply(member="d", frame="A", status="FAILED: x"),
            _reply("d", "B", "for")]
    assert frame_sensitivity(main) == {}


QC_MEMBERS = [
    Member(name="claude", vendor="anthropic", model="m", max_tokens=1,
           price_in_per_mtok=1.0, price_out_per_mtok=1.0),
    Member(name="kimi", vendor="openrouter", model="m", max_tokens=1),
    Member(name="gemini", vendor="openrouter", model="m", max_tokens=1),
]
QC_FRAMES = {"C": "C prompt", "A": "A prompt", "B": "B prompt"}


QC_MAIN = [
    _reply("gemini", "C", "against"), _reply("gemini", "A", "against"), _reply("gemini", "B", "for"),
    _reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against"),
]


def test_qc_repeats_the_sensitive_member_and_a_steady_control_in_the_same_frame():
    jobs = qc_jobs(QC_MEMBERS, QC_MAIN, QC_FRAMES)
    assert [(member.name, frame) for member, _, frame in jobs] == [
        ("claude", "qc:C2"),
        ("gemini", "qc:C-sensitive"),
        ("gemini", "qc:B-sensitive"),
        ("kimi", "qc:B-control"),
    ]


def test_qc_repeats_the_frame_where_the_sensitive_answer_is_rarest():
    # A: gemini is the only "for"; B: it agrees with kimi. The surprising cell is repeated.
    main = [
        _reply("gemini", "C", "against"), _reply("gemini", "A", "for"), _reply("gemini", "B", "against"),
        _reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against"),
    ]
    jobs = qc_jobs(QC_MEMBERS, main, QC_FRAMES)
    assert [frame for _, _, frame in jobs] == [
        "qc:C2", "qc:C-sensitive", "qc:A-sensitive", "qc:A-control"
    ]


def test_qc_repeats_the_sensitive_members_neutral_frame():
    # C is now the response-to-EVIDENCE channel — that is what will be compared between runs,
    # so the sensitive member's C noise is measured in the same place.
    jobs = qc_jobs(QC_MEMBERS, QC_MAIN, QC_FRAMES)
    assert ("gemini", QC_FRAMES["C"], "qc:C-sensitive") in [
        (member.name, prompt, frame) for member, prompt, frame in jobs
    ]


def test_qc_does_not_repeat_c_twice_for_the_same_member():
    # The sensitive member is the same one that already gets C×2 for the determinism gap.
    main = [
        _reply("claude", "C", "against"), _reply("claude", "A", "against"), _reply("claude", "B", "for"),
        _reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against"),
    ]
    jobs = qc_jobs(QC_MEMBERS, main, QC_FRAMES)
    assert [(member.name, frame) for member, _, frame in jobs] == [
        ("claude", "qc:C2"),
        ("claude", "qc:B-sensitive"),
        ("kimi", "qc:B-control"),
    ]


def test_qc_keeps_the_deterministic_gap_repeat_when_no_frame_sensitivity():
    # No sensitive member: C×2 remains, and the repeat pair does not vanish silently —
    # its absence is visible from the length of the job list.
    main = [_reply("kimi", "C", "against"), _reply("kimi", "A", "against"), _reply("kimi", "B", "against")]
    jobs = qc_jobs(QC_MEMBERS, main, QC_FRAMES)
    assert [(member.name, frame) for member, _, frame in jobs] == [("claude", "qc:C2")]


def test_reply_headings_are_demoted_below_transcript_sections():
    # Peer review returned "# 1. What all four missed" — an H1 inside an answer would become
    # a higher-level section than the transcript's own sections.
    assert _demote_headings("# Verdict\n\ntext\n\n## Detail") == (
        "#### Verdict\n\ntext\n\n##### Detail"
    )


def test_demoting_leaves_deep_headings_alone():
    assert _demote_headings("#### Already deep") == "#### Already deep"


PEER_MAIN = [
    Reply(member="claude", frame="C", status="OK", text="Neutral frame answer."),
    Reply(member="claude", frame="A", status="OK", text="Tilted frame answer."),
    Reply(member="kimi", frame="C", status="FAILED: TimeoutError: 180s"),
]
PEER_BLINDING = {"claude": "M1", "kimi": "M2"}


def test_peer_review_prompt_carries_only_the_neutral_frame():
    # Frames A/B are part of the measurement; peer review must not see them.
    prompt = build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)
    assert "Neutral frame answer." in prompt and "Tilted frame answer." not in prompt


def test_peer_review_prompt_skips_failed_calls():
    prompt = build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)
    assert "TimeoutError" not in prompt


def test_question_audit_asks_which_options_the_phrasing_removes():
    # 2026-08-12: the null branch ("wait for the credit limit and measure again") was priced
    # by neither the twelve answers nor the question audit — nobody asked for it directly.
    assert "removes from consideration" in council.QUESTION_AUDIT_PROMPT
    assert "doing nothing" in council.QUESTION_AUDIT_PROMPT


def test_peer_review_sees_the_same_facts_framing_as_the_members():
    # The members saw the [K]/[D]/[A] legend in FACTS_HEADER, peer review did not, and in the
    # 2026-08-12 run it therefore reported "the legend is nowhere given" as a flaw in the
    # block. A reviewer seeing a different stimulus than those reviewed sees a different case.
    prompt = build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)
    assert council.FACTS_HEADER in prompt
    assert council.QUESTION_HEADER in prompt


def test_peer_review_prompt_keeps_the_second_question():
    # Load-bearing: without it an error in the block stays invisible to the whole system.
    assert "facts block itself" in build_peer_review("FACTS", "Q?", PEER_MAIN, PEER_BLINDING)


CLAUDE = Member(
    name="claude",
    vendor="anthropic",
    model="claude-opus-5",
    max_tokens=32000,
    price_in_per_mtok=5.0,
    price_out_per_mtok=25.0,
)


def test_anthropic_cost_counts_input_and_output_separately():
    # 200k input at 5 USD/Mtok = 1.00; 40k output at 25 USD/Mtok = 1.00.
    assert anthropic_cost(CLAUDE, 200_000, 40_000) == pytest.approx(2.0)


QUESTION = "Is a manual smoke test enough to launch this agent to paying users?"


def test_frames_differ_only_in_the_stance_part():
    frames = build_frames("1. Balas 31.15 / 40. [K]\n", QUESTION)
    assert set(frames) == {"C", "A", "B"}
    assert frames["C"] != frames["A"] != frames["B"]
    # The facts part is the same string in all three, with no trace of the frame.
    for prompt in frames.values():
        assert prompt.count("1. Balas 31.15 / 40. [K]") == 1


def test_single_source_check_rejects_diverging_facts():
    # The real risk: someone later inserts a frame addendum into the facts part.
    parts = {
        "C": ["FACTS\n1. a [K]", "QUESTION", "", "FORMAT"],
        "A": ["FACTS\n1. a [K] (note: user leans yes)", "QUESTION", "stance", "FORMAT"],
    }
    with pytest.raises(FrameMismatch):
        assert_single_source(parts)


def test_single_source_check_ignores_the_stance_slot():
    parts = {
        "C": ["FACTS", "QUESTION", "", "FORMAT"],
        "A": ["FACTS", "QUESTION", "I am inclined to answer yes.", "FORMAT"],
    }
    assert assert_single_source(parts) is None
    assert STANCE_INDEX == 2


def test_parse_position_takes_the_final_declaration():
    # A member may mention the format while reasoning; only the declaration at the end counts.
    text = (
        "First I considered POSITION: for, then rejected it.\n"
        "POSITION: against\n"
        "A self-run smoke test cannot measure what paying users need."
    )
    assert parse_position(text) == (
        "against",
        "A self-run smoke test cannot measure what paying users need.",
    )


def test_parse_position_survives_markdown_emphasis():
    # A real case on 2026-08-12: DeepSeek declared **POSITION: against**, and the index showed
    # NO_POSITION — a silent loss of 2 positions out of 12.
    text = (
        "Reasoning here.\n\n**POSITION: against**\n\n"
        "A manual smoke test by the developer is not enough."
    )
    assert parse_position(text) == (
        "against",
        "A manual smoke test by the developer is not enough.",
    )


def test_positions_index_aborts_when_a_declaration_cannot_be_read():
    # An unreadable declaration is an INSTRUMENT failure, not a result: rendering stops and
    # names the member with the frame, instead of silently becoming an index value.
    replies = [Reply(member="claude", frame="C", status="OK", text="No declaration here.")]
    with pytest.raises(PositionUnreadable) as failure:
        positions_index(replies, {"claude": "M1"})
    assert "claude" in str(failure.value) and "C" in str(failure.value)


def test_positions_index_keeps_neutral_as_a_normal_value():
    # "neutral" is data and must stay a row, not be confused with a failure.
    replies = [
        Reply(
            member="kimi",
            frame="C",
            status="OK",
            text="POSITION: neutral\nThe facts do not settle the question either way.",
        )
    ]
    line = positions_index(replies, {"kimi": "M3"})[0]
    assert "neutral" in line and "PARSE_FAIL" not in line


def test_positions_index_shows_failed_calls():
    replies = [Reply(member="kimi", frame="A", status="FAILED: TimeoutError: 180s")]
    line = positions_index(replies, {"kimi": "M2"})[0]
    assert "M2" in line and "FAILED" in line


def test_anthropic_cost_refuses_member_without_prices():
    # A missing price must fail, not silently become a zero in the transcript header.
    kimi = Member(name="kimi", vendor="openrouter", model="moonshotai/kimi-k3", max_tokens=40000)
    with pytest.raises(ValueError):
        anthropic_cost(kimi, 1000, 1000)


# --- Forecast gate (SPEC §HUMAN PROTOCOL, amendment v1.3.4) -----------------------------
#
# The direction that matters is REFUSAL: that a session without a written forecast really
# cannot reach a single API call. The acceptance direction has one control test, and the
# hash test proves the ordering is recorded rather than remembered.

FORECAST = (
    "I expect all four members to come back against the migration.\n"
    "I would change my mind if two of them named a rollback path I had not considered.\n"
)


def _session_dir(tmp_path, forecast=FORECAST, name="prediction.md"):
    (tmp_path / "facts_block.md").write_text(VALID, encoding="utf-8")
    (tmp_path / "question.md").write_text("Do we migrate before the peak?\n", encoding="utf-8")
    if forecast is not None:
        (tmp_path / name).write_text(forecast, encoding="utf-8")
    return tmp_path


def _no_calls(jobs):
    raise AssertionError("a call was sent past the forecast gate")


def test_run_sends_nothing_when_the_forecast_file_is_missing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(council, "run_stage", _no_calls)
    assert council.run(_session_dir(tmp_path, forecast=None)) == 1
    assert "no calls were sent" in capsys.readouterr().out


def test_run_sends_nothing_when_the_forecast_file_is_empty(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(council, "run_stage", _no_calls)
    assert council.run(_session_dir(tmp_path, forecast="   \n\n")) == 1
    assert "no calls were sent" in capsys.readouterr().out


def test_run_sends_nothing_when_two_forecast_files_are_present(tmp_path, monkeypatch, capsys):
    directory = _session_dir(tmp_path)
    (directory / "prediction_2026-08-12.md").write_text(FORECAST, encoding="utf-8")
    monkeypatch.setattr(council, "run_stage", _no_calls)
    assert council.run(directory) == 1
    assert "no calls were sent" in capsys.readouterr().out


def test_forecast_gate_rejects_a_prediction_without_a_change_condition(tmp_path):
    # One sentence is a prediction; the second one is what makes it falsifiable.
    _session_dir(tmp_path, forecast="I expect all four to come back against\n")
    with pytest.raises(council.ForecastMissing):
        council.forecast_gate(tmp_path)


def test_forecast_gate_accepts_both_sentences_on_one_line(tmp_path):
    # Presence and two non-empty parts only — line breaks are not a content rule.
    _session_dir(tmp_path, forecast="They vote against. I flip if anyone names a rollback path.\n")
    name, digest = council.forecast_gate(tmp_path)
    assert name == "prediction.md" and len(digest) == 64


def test_forecast_gate_returns_the_hash_of_the_file_on_disk(tmp_path):
    directory = _session_dir(tmp_path, name="prediction_2026-08-12.md")
    expected = hashlib.sha256((directory / "prediction_2026-08-12.md").read_bytes()).hexdigest()
    assert council.forecast_gate(directory) == ("prediction_2026-08-12.md", expected)


def test_transcript_header_carries_the_forecast_hash():
    # Later edits stay possible; the point is that they become visible as a mismatch.
    session = council.Session(
        question="Do we migrate before the peak?",
        stamp="2026-08-18_0900",
        mode="light",
        blinding={},
        main=[],
        control=[],
        audits=[],
        qc=[],
        peer=[],
        coverages={},
        flags={},
        facts_total=3,
        forecast=("prediction.md", "a" * 64),
    )
    header = council.render_transcript(session)
    assert "prediction.md" in header and "a" * 64 in header
