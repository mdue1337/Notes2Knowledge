# Mock-Exam Mode Design

## Why

`oral-mode` trains explaining one concept back. A SWEA oral exam is a different task: pick a random 1-page question, prepare for 30 min, present for 12 min over Zoom screen share (concrete solution + theory + relations), then answer the examiner's probes. You cannot pass on theory alone. `mock-exam` simulates that whole loop. It stays true to this repo's rule: it applies pressure and never supplies content.

Goal (from the user): the revision must leave them **able to formulate the answers themselves**.

## Approaches

- **A. Mock-exam mode (chosen).** Full exam loop on real demo questions, spoken presentation, examiner probes. Trains the concrete and the oral parts.
- **B. Map exam areas onto oral-mode.** Theory only. Rejected: it misses the concrete half, which is the part that decides pass or fail.

Presentation input: spoken (Zoom screen share + local recording, transcribed with whisper). Chosen over typed bullets because typing trains writing, not talking.

Question source: **known demo questions**, each mocked once on its area's day. The point is a worked solution for every question. Final day: random known questions, re-solved from scratch.

## Non-goals / anti-goals

- Never writes or fixes the user's code, scripts, tables, or probe answers. Never hints at a solution. This holds **even when the user objects**. The user asked for this to be enforced.
- Never writes to note-vault (existing read-only rule).
- No timer UI or recording app of its own. It uses existing tools.

## Flow (`.claude/skills/mock-exam/SKILL.md`)

1. **Pick.** Arguments: a question id (`0.12`), an area name (next un-mocked question in it), or `random` (any known question, for the final day). The skill lists questions with `python3 scripts/exam.py questions` and prints the chosen question's full text with `python3 scripts/exam.py question 0.12`. Questions already mocked come from `progress.py`.
2. **Prep, 30 min.** The skill starts a background `sleep 1800` (Bash `run_in_background`), so the session is notified when time is up. The user works in `<EXAM_PATH>/<N. Area>/Q0.N/`. The skill answers only logistics questions during prep.
3. **Present, ≤12 min.** The user records on the Windows/CUDA machine: a solo Zoom meeting with screen share and local recording (`audio_only.m4a`). The user then gives either the recording path, and the skill runs `python3 scripts/transcribe.py <file> <qid>`, or the path of a transcript already made with the same script. The transcript is saved to `<EXAM_PATH>/mocks/<date>-<qid>.md` (outside note-vault) with the audio length in its header, compared against 12 min.
4. **Examine.** The skill reads the transcript plus the files in the area folder and `Q0.N/` (that is the "screen share"), then acts as Henrik. The presentation is in Danish with English terms. If a word looks garbled by transcription, the skill asks about it rather than counting it as a gap. It asks 3–5 probes **one at a time** and waits for each answer. The probes come from gaps in the presentation and from the typical probes (main-method instantiation, why this pattern, hot/frozen spots, direct/indirect input, unit vs integration, relation to compositional design).
5. **Feedback.** A verdict on five criteria: concrete part shown · theory/terminology · relations to other topics · Java correctness (statement level) · timing/structure (intro → question → solution → closing). Each criterion is ok or gap; a gap names what is missing, never what the answer is.
6. **Record.** `progress.py record SWEA <area> <qid> struggled|solid`, plus one record per probe concept.

## Components

| File | Change |
|---|---|
| `.claude/skills/mock-exam/SKILL.md` | new: the flow above + the no-generation rule (refuse, then point to the user's own notes/week file) |
| `scripts/exam.py` | new: reads `EXAM_PATH` and the demo PDF via `pdftotext`, splits it on the `0.N <Area>` headings; `questions`, `question <id>` |
| `scripts/transcribe.py` | new, ~20 lines: faster-whisper, `language=da`, `initial_prompt` = contents of `<EXAM_PATH>/whisper-terms.txt` (course terms, so English terms transcribe correctly); model/device from config.env (`large-v3`, `cuda`). Must run on Windows (same as Slides2Grades: `py` there) |
| `config.env` | `VAULT_PATH`, `EXAM_PATH`, `WHISPER_*`. One config per machine |
| `tests/test_exam.py` | question splitting against a small text fixture |

Exam-vault side (outside this repo): `CLAUDE.md` with the same no-generation rule, so any Claude session opened in exam-vault enforces it as well.

## Constraints

- Recording + transcription happen on the Windows/CUDA machine; Zoom is tested there too. The skill must work whether it runs there or on Linux (with a transcript path).
- exam-vault must reach the machine running the skill (the user's sync/copy, not built here).
- Danish speech, English terms: `da` + term prompt. `.courseinfo.yaml` `whisper_language: en` is left alone (it is for lectures).

## Left to the builder

PDF splitting details, transcript file format, exact probe wording.
