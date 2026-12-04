from pathlib import Path

from exam import mocked_ids, split_questions
from transcribe import format_transcript

PDF_TEXT = """\
  0.1   Test-driven development. . . . . . . . . . . .      2
  0.10 Variability Management. . . . . . . . . . . . .     11
    0.1     Test-driven development.
    Breakthrough body
   0.10     Variability Management.
    Variability body
     0.12        Test Doubles and unit/integration testing
    Doubles body
"""


def test_split_ignores_toc_and_keeps_ids_distinct():
    questions = split_questions(PDF_TEXT)
    assert set(questions) == {"0.1", "0.10", "0.12"}
    assert questions["0.1"] == ("Test-driven development", "Breakthrough body")
    assert questions["0.10"][1] == "Variability body"


def test_area_names_normalized():
    questions = split_questions(PDF_TEXT)
    assert questions["0.10"][0] == "Variability management"
    assert questions["0.12"][0] == "Test doubles and unit/integration testing"


def test_mocked_ids(tmp_path: Path):
    (tmp_path / "2026-12-05-0.10.md").write_text("x")
    (tmp_path / "2026-12-05-0.23.md").write_text("x")
    assert mocked_ids(tmp_path) == {"0.10", "0.23"}
    assert mocked_ids(tmp_path / "missing") == set()


def test_format_transcript_over_time():
    out = format_transcript("0.12", "hej med dig", 725)
    assert "12:05" in out and "OVER 12 MIN" in out and "hej med dig" in out


def test_format_transcript_within_time():
    out = format_transcript("0.12", "tekst", 600)
    assert "10:00" in out and "OVER" not in out
