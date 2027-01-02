"""Notes that were counted wrong without a word (2.3.3). One test per bug; each failed on 2.3.2."""
import json
import pathlib
import subprocess
import sys
import tempfile

TOOL = pathlib.Path(__file__).resolve().parent.parent / "tools" / "aggregate_notes.py"
BASE = {"confidence": "high", "archetype": "game frame with a hud", "duration_s": 20}


def note(i, **kw):
    return dict(BASE, id=f"n{i}", **kw)


def run(rows, *extra, folder_input=False):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "n.jsonl")
        p.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        counts = pathlib.Path(d, "c.json")
        args = [a.replace("@", d + "/") for a in extra]
        src = d if folder_input else str(p)
        r = subprocess.run([sys.executable, "-I", str(TOOL), src, *args, "--json", str(counts)], capture_output=True, text=True, timeout=60)
        body = p.read_text(encoding="utf-8")
        return r.returncode, r.stderr, (json.loads(counts.read_text()) if counts.exists() else {}), body


def test_no_logo_ending_is_not_counted_as_a_logo():
    code, err, c, _ = run([note(1, ending_cta="no logo, cuts to black"), note(2, ending_cta="no end card")])
    ends = dict(c["ending_families"])
    assert code == 0 and "logo or wordmark" not in ends and ends.get("no end card") == 2, (err, ends)


def test_a_mix_of_music_and_effects_counts_as_a_mix():
    code, err, c, _ = run([note(1, sound={"type": "mix of music and sfx"}), note(2, sound={"type": "music + sfx"})])
    assert dict(c["sound_type"]).get("mix") == 2, c["sound_type"]


def test_slow_build_with_a_space_is_a_slow_build():
    code, err, c, _ = run([note(1, pacing={"rhythm": "slow build"})])
    assert dict(c["rhythm"]).get("slow-build") == 1, c["rhythm"]


def test_a_loop_note_that_says_yes_counts_as_a_loop():
    code, err, c, _ = run([note(1, loop="loop note: yes, seamless"), note(2, loop="does not loop")])
    assert c["loops_back"] == 1, c["loops_back"]


def test_no_transitions_reports_zero_uses():
    code, err, c, _ = run([note(1)])
    assert code == 0 and c["transition_uses"] == 0, c.get("transition_uses")


def test_two_notes_without_an_id_that_share_a_long_start_both_count():
    long = "x" * 300
    a = dict(BASE, archetype=long + " one")
    b = dict(BASE, archetype=long + " two")
    code, err, c, _ = run([a, b])
    assert c["reels"] == 2, (err, c.get("reels"))


def test_out_never_replaces_a_notes_file_found_inside_an_input_folder():
    code, err, c, body = run([note(1)], "--out", "@n.jsonl", folder_input=True)
    assert code == 2 and "nothing was counted" in err and '"id": "n1"' in body, (code, err, body[:80])
