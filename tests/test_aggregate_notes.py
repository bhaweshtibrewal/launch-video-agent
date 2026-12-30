"""Tests for tools/aggregate_notes.py. A tiny invented fixture; the id field must never be printed."""
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "aggregate_notes.py"
IDS = ["fixture-id-" + "a1", "fixture-id-" + "b2", "fixture-id-" + "c3"]


def _fixture(folder):
    rows = [
        {"id": IDS[0], "confidence": "high", "archetype": "product speaks as narrator", "duration_s": 24},
        {"id": IDS[1], "confidence": "medium", "archetype": "game frame with a hud", "duration_s": 31},
        {"id": IDS[2], "confidence": "low", "archetype": "receipt as frame", "duration_s": 18},
        {"id": IDS[0], "confidence": "high", "archetype": "duplicate of the first note", "duration_s": 24},
    ]
    path = pathlib.Path(folder) / "notes.jsonl"
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\nnot json\n", encoding="utf-8")
    return path


def _run(*args):
    return subprocess.run([sys.executable, "-I", str(TOOL), *args], capture_output=True, text=True, timeout=60)


def test_counts_dedupe_and_low_confidence():
    with tempfile.TemporaryDirectory() as d:
        notes = _fixture(d)
        out_json = pathlib.Path(d) / "counts.json"
        res = _run(str(notes), "--json", str(out_json), "--out", str(pathlib.Path(d) / "report.md"))
        assert res.returncode == 0, res.stderr
        counts = json.loads(out_json.read_text())
        assert counts["notes_total"] == 3
        assert counts["reels"] == 2 and counts["excluded_low"] == 1
        assert counts["bad_lines"] == 1


def test_ids_never_printed():
    with tempfile.TemporaryDirectory() as d:
        notes = _fixture(d)
        report = pathlib.Path(d) / "report.md"
        res = _run(str(notes), "--out", str(report), "--include-low")
        text = res.stdout + res.stderr + report.read_text()
        assert not any(i in text for i in IDS)


def test_no_notes_exits_2():
    with tempfile.TemporaryDirectory() as d:
        assert _run(d).returncode == 2
