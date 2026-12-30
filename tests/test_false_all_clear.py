"""Hard notes that once crashed the count or were counted wrong without a word."""
import json
import pathlib
import subprocess
import sys
import tempfile

TOOL = pathlib.Path(__file__).resolve().parent.parent / "tools" / "aggregate_notes.py"
GOOD = {"id": "one", "confidence": "high", "archetype": "game frame with a hud", "transitions": ["hard cut"], "duration_s": 20}


def run(body, *args):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "n.jsonl")
        p.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        counts = pathlib.Path(d, "c.json")
        args = [a.replace("@", d + "/") for a in args]
        r = subprocess.run([sys.executable, "-I", str(TOOL), str(p), *args, "--json", str(counts)], capture_output=True, text=True, timeout=60)
        return r.returncode, r.stderr, json.loads(counts.read_text()) if counts.exists() else {}


def lines(*rows):
    return "\n".join(json.dumps(r) for r in rows) + "\n"


def test_a_line_that_is_a_list_is_named_and_left_out():
    code, err, counts = run(lines([1, 2], "x", 3, GOOD))
    assert code == 0 and counts["reels"] == 1 and counts["bad_lines"] == 3 and "n.jsonl:1: not a JSON object" in err, err


def test_fields_of_the_wrong_type_are_named():
    bad = dict(GOOD, id="two", transitions="hard cut", hook_0_2s="a question", structure=["beat"], sound={"sfx_used": "click"})
    code, err, counts = run(lines(GOOD, bad))
    assert code == 0 and counts["reels"] == 2 and counts["transition_uses"] == 1, (err, counts.get("transition_uses"))
    for field in ("transitions", "hook_0_2s", "a beat in structure", "sfx_used"):
        assert f"n.jsonl:2: {field}" in err, err


def test_a_file_with_a_mark_keeps_its_first_note():
    for enc in ("utf-8-sig", "utf-16"):
        code, err, counts = run(lines(GOOD).encode(enc))
        assert code == 0 and counts["reels"] == 1 and counts["bad_lines"] == 0, err


def test_nothing_counted_is_exit_2():
    for body, args in (("", ()), ("not json\n", ()), (lines(GOOD), ("@gone",)), (lines(dict(GOOD, confidence="low")), ()),
                       (lines(GOOD), ("--out", "@n.jsonl"))):
        code, err, _ = run(body, *args)
        assert code == 2 and "nothing was counted" in err, (body, args, err)
