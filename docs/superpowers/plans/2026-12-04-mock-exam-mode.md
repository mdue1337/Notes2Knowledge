# Mock-Exam Mode Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a `mock-exam` skill that runs the SWEA oral-exam loop on the known demo questions. Also set up the exam-vault Day 0 material.

**Architecture:** Two small scripts (`exam.py` for questions, `transcribe.py` for whisper) beside the existing `vault.py`/`progress.py`. A thin SKILL.md holds the examiner behaviour. The exam-vault side is plain files.

**Tech Stack:** Python 3 stdlib, `pdftotext` (poppler), `faster-whisper` (Windows/CUDA machine only), drawio XML.

**Spec:** `docs/superpowers/specs/2026-12-04-mock-exam-mode-design.md`

## Global Constraints

- Never writes to note-vault. Transcripts go to `<EXAM_PATH>/mocks/`.
- Never generates the user's answers, code, scripts or table contents. UML skeletons and empty templates are allowed.
- `transcribe.py`: `language="da"`, `initial_prompt` = `<EXAM_PATH>/whisper-terms.txt`, model/device from `WHISPER_MODEL_SIZE`/`WHISPER_DEVICE` (defaults `large-v3`/`cuda`).
- Config keys: `VAULT_PATH` (semester folder), `EXAM_PATH`.

## Review Focus

- Question id `0.1` must not match `0.10`–`0.19`. Test: `question("0.1")` returns only the Breakthrough TDD text.
- The PDF table of contents repeats every heading. Splitting must use the body headings, not the ToC lines. Test: the fixture includes a ToC line with dot leaders.
- A mocked question is one with any `mocks/*-<qid>.md`. `0.1` must not count `0.10` as mocked. Test in `test_mocked_ids`.
- Unknown id: clean stderr message, exit 1.
- Missing `whisper-terms.txt`: transcribe without a prompt, no crash.

---

### Task 1: `exam.py`

**Files:** Create `scripts/exam.py`, `tests/test_exam.py`.

**Interfaces — Produces:**
- `split_questions(text: str) -> dict[str, tuple[str, str]]`: qid → (area, body)
- `mocked_ids(mocks_dir: Path) -> set[str]`
- CLI: `exam.py questions` prints `qid<TAB>area<TAB>mocked|-`; `exam.py question <qid>` prints the body.
- Reads `EXAM_PATH` via `vault.load_config`; the PDF is `<EXAM_PATH>/demo-question-2025.pdf`, read with `pdftotext -layout`.

- [ ] Tests: ToC line ignored; `0.1` ≠ `0.10`; area names stripped of trailing dot/space; `mocked_ids` from `2026-12-05-0.23.md` → `{"0.23"}`.
- [ ] Implement: body heading regex `^\s*(0\.\d+)\s+(.+?)\.?\s*$` on lines without dot leaders (`. . .`).
- [ ] `pytest -q` green.

### Task 2: `transcribe.py`

**Files:** Create `scripts/transcribe.py`, add to `tests/test_exam.py`.

**Interfaces — Produces:** `format_transcript(qid: str, text: str, seconds: float) -> str` (header with `mm:ss` and `OVER 12 MIN` flag); CLI `transcribe.py <audio> <qid>` writes `<EXAM_PATH>/mocks/<YYYY-MM-DD>-<qid>.md` and prints it.

- [ ] Tests: 725 s → contains `12:05` and `OVER`; 600 s → `10:00`, no `OVER`.
- [ ] Implement with lazy `faster_whisper` import; duration from `info.duration`.

### Task 3: `mock-exam` skill + config

**Files:** Create `.claude/skills/mock-exam/SKILL.md`, `config.env`; modify `config.example.env`, `README.md` (modes table row).

- [ ] SKILL.md follows spec Flow 1–6 and the refusal rule.
- [ ] `python3 scripts/exam.py questions` lists 26 questions against the real PDF.

### Task 4: exam-vault Day 0 material

**Files (in `/home/mdue1337/exam-vault/SWEA`):** `CLAUDE.md`, `whisper-terms.txt`, 9 area folders (each with `Script.md`/`Probes.md` headings only), drawio skeletons for areas 3, 4, 6, 7, 9, a copy of the user's `Design Patterns.drawio` for area 5, empty `EC-table.csv`/`Testcase-table.csv` for area 2, a copy of `10-Compositional.java` as area 6 `Skeleton.java`.

- [ ] Every `.drawio` parses as XML.
