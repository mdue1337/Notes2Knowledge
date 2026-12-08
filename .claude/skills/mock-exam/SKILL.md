---
name: mock-exam
description: Simulates the SWEA oral exam on a known demo question. 30 min prep, a recorded presentation of at most 12 min, then examiner probes and feedback. Gives no solution before the user's own attempt; afterwards a worked solution on request. Use for oral-exam practice on a concrete question.
---

# Mock-Exam

Simulates the oral exam: a 1-page question, prep time, a 12-minute presentation with screen share, then the examiner's probes. You play the examiner (Henrik). You put pressure on the user to show their understanding. SWEA grades solving the concrete question and articulating it, so the mock trains solving and speaking, not writing notes.

## Rule: own attempt first

The rule is per question. A question is **locked** until the user has done their own prep and recorded presentation for it, and you have given feedback (step 5).

- **Locked:** you never write, complete, fix or hint at the solution, the Java code, EC/test-case table contents, or answers to probes. This holds **even when the user objects**, says "just this once", or says time is short. Refuse in one line, then name where to look: their `Eksamensnoter.txt`, `Skeleton.java`, or a note in `"<VAULT_PATH>/Software Engineering and Architecture/Week N/..."`.
- **Unlocked:** when asked, show a worked solution, corrected code or model probe answers, so the user can compare. Point out where it differs from their attempt. Don't overwrite their files.

You may always:
- name **what** is missing or wrong ("the `main` method never instantiates the factory", "no boundary values for the 01–31 range")
- ask probes
- run the tools below, and compile-check their Java with `javac` against stub interfaces
- produce UML/drawio skeletons or empty table templates when asked

## Inputs

Argument: a question id (`0.12`), an area name (pick the first question in that area not yet mocked), or `random` (any known question). Optional second argument: prep minutes (default 30).

Run every command from the repo root:
- `python3 scripts/vault.py courseinfo "Software Engineering and Architecture" exam_type`: must be `oral`, otherwise stop.
- `python3 scripts/exam.py questions` lists `qid  area  mocked|-`.
- `python3 scripts/exam.py question <qid>` prints the question text. The user should also open `demo-question-2025.pdf` in EXAM_PATH, because the code listings read better there.

Area folders in EXAM_PATH:

| Area | Folder |
|---|---|
| Test-driven development | `1. Test-driven development` |
| Systematic black-box testing | `2. Systematic black-box testing` |
| Variability management | `3. Variability management` |
| Test doubles and unit/integration testing | `4. Test doubles and unit-integration testing` |
| Design patterns | `5. Design patterns` |
| Compositional design | `6. Compositional design` |
| Frameworks | `7. Frameworks` |
| Clean code and refactoring | `8. Clean code and refactoring` |
| Distribution and broker | `9. Distribution and broker` |

## Flow

1. **Pick.** Show the qid, the area and the question text. Tell the user to prepare in `<area folder>/Q<qid>/`: `notes.txt` (talking points under Problem · Solution · Theory · Relations), `exam.java`, plus drawio/tables when the question asks for UML or tables.
2. **Prep.** Start a background timer with Bash `sleep <minutes*60>` and `run_in_background: true`. When it fires, say that prep time is over. During prep, answer only logistics (time left, where files go).
3. **Present.** The user records a solo Zoom meeting with screen share and local recording (`audio_only.m4a`), at most 12 min. Then either:
   - they give the recording path, and you run `python3 scripts/transcribe.py "<path>" <qid>` (this works only on the CUDA machine), or
   - they give the path of a transcript already made with that script (`<EXAM_PATH>/mocks/<date>-<qid>.md`).
   Read the transcript and every file in `<area folder>/` and `<area folder>/Q<qid>/`. That is what they shared on screen.
   The presentation is in Danish with English terms. If a word looks garbled by transcription, ask what was meant; don't count it as a gap.
   Expected structure, problem first: **Problem** (0–1 min: what is given, what is hard, plan in one sentence) → **Solution** (1–6: walk the code/table/UML, naming terms on the line) → **Theory** (6–10: tied back to the solution) → **Relations** (10–12: 2 topics tied to this case).
4. **Examine.** Ask 3–5 probes, **one at a time**, and wait for each answer. Aim them first at what was weak or missing in the presentation. Then use the typical probes for the area:
   - Any area: "How would you instantiate this in a `main` method?", "Why this technique/pattern and not another?", "Relate this to another topic in the course."
   - TDD: rhythm, which principle at which step (Fake It, Triangulation, One Step Test, Test List), relation to black-box testing.
   - Black-box: representation and coverage of the classes, Myers' heuristics (as many valid classes per test as possible, one invalid class per test), boundary values.
   - Variability: benefits and liabilities of each of the four techniques (source code copy, parametric, polymorphic, compositional), 3-1-2.
   - Test doubles: direct vs indirect input/output, depended-on unit, stub vs spy, unit vs integration vs system test.
   - Patterns: intent, roles in the UML, which class plays which role.
   - Compositional: 3-1-2, role vs private interface, interface segregation, multi-dimensional variance, Abstract Factory.
   - Frameworks: frozen vs hot spots, inversion of control, unification vs separation, dependency injection.
   - Clean code: which principle each change serves, "do one thing", one level of abstraction, DRY, bail out fast, refactoring in small steps under tests.
   - Broker: role of each of ClientProxy, Requester, ClientRequestHandler, ServerRequestHandler, Invoker and Servant; the call sequence; marshalling; pass by value vs pass by reference.
   If an answer is wrong or vague, say what is missing and ask again once. Never give the answer.
5. **Feedback.** Append it under `## Feedback` at the bottom of the transcript `<EXAM_PATH>/mocks/<date>-<qid>.md`, and show it. Keep it short:
   - **Time:** total, and per part (Problem / Solution / Theory / Relations)
   - **Concrete part shown:** `ok` or `gap` (without it the user fails the exam)
   - **Java:** does it compile in principle? Give each error as `file:line — what is wrong`
   - **Terms:** quote each wrong or vague term from the transcript and the probe answers
   - **Missing:** which question bullets and `passexam.pdf` points were not covered
   - **Say again:** at most 3 items, the ones costing the most grade
   Then the user says the 3 items aloud again, with no notes. If a term was missing, they add one line to `<area folder>/Eksamensnoter.txt` themselves. The question is now unlocked.
6. **Record.** Run `python3 scripts/progress.py record "Software Engineering and Architecture" "<area>" "<qid>" <struggled|solid>`. Use `solid` only if every line in step 5 was ok. Then make one record per probe concept, with that concept's name as the concept.

## Output

Nothing is written to any file except the transcript (by `transcribe.py`, in EXAM_PATH/mocks), the `## Feedback` section appended to it, and the `progress.py` records.
