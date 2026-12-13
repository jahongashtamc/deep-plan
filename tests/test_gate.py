"""deep-plan gate.py o'z testlari (85.3).

Yangi buyruqlar: record -> EVIDENCE.jsonl, verify dalil talabi, log, sir skani.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

GATE = Path(__file__).resolve().parents[1] / "scripts" / "gate.py"


def _run(root: Path, *args: str):
    return subprocess.run(
        [sys.executable, str(GATE), *args],
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )


def _project(tmp_path: Path) -> Path:
    (tmp_path / ".deep-plan").mkdir(parents=True, exist_ok=True)
    return tmp_path


def test_record_pass_and_fail(tmp_path):
    root = _project(tmp_path)
    ok = _run(root, "record", sys.executable, "-c", "print('salom')")
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert "EVIDENCE: PASS" in ok.stdout

    bad = _run(root, "record", sys.executable, "-c", "import sys; sys.exit(3)")
    assert bad.returncode == 1
    assert "EVIDENCE: FAIL" in bad.stdout

    rows = [
        json.loads(line)
        for line in (root / ".deep-plan" / "EVIDENCE.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(rows) == 2
    assert rows[0]["ok"] is True and rows[0]["exit_code"] == 0
    assert rows[1]["ok"] is False and rows[1]["exit_code"] == 3
    assert len(rows[0]["stdout_sha256"]) == 64


def test_log_appends_time_entry(tmp_path):
    root = _project(tmp_path)
    result = _run(root, "log", "test ishi", "10 daqiqa", "8 daqiqa", "--note", "sinov")
    assert result.returncode == 0, result.stdout + result.stderr
    line = (root / ".agents" / "time-log.md").read_text(encoding="utf-8").strip().splitlines()[-1]
    assert "test ishi" in line and "~10 daqiqa" in line and "sinov" in line


def test_load_evidence_tolerates_broken_lines():
    sys.path.insert(0, str(GATE.parent))
    import gate  # noqa: PLC0415

    tmp = Path(os.environ.get("TEMP", ".")) / "gate_evidence_test"
    tmp.mkdir(parents=True, exist_ok=True)
    path = tmp / "EVIDENCE.jsonl"
    path.write_text('{"ok": true}\nnot json\n{"ok": false}\n', encoding="utf-8")
    rows = gate.load_evidence(tmp)
    assert [row["ok"] for row in rows] == [True, False]


def test_secret_scan_detects_added_secret(tmp_path):
    sys.path.insert(0, str(GATE.parent))
    import gate  # noqa: PLC0415

    repo = tmp_path / "repo"
    repo.mkdir()
    run = lambda *a: subprocess.run(["git", *a], cwd=str(repo), capture_output=True, text=True)
    run("init", "-q")
    run("config", "user.email", "t@example.com")
    run("config", "user.name", "t")
    (repo / "a.txt").write_text("salom\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-qm", "init")
    (repo / "a.txt").write_text("salom\nsk-test1234567890abcdef\n", encoding="utf-8")
    findings = gate.secret_scan(repo)
    assert findings, "sir topilmadi"
    assert any("openai" in item for item in findings)
