---
name: oral-mode
description: Term quiz for oral-exam courses, per exam area. Mostly "recognise" (a situation or code: name the term) and "connect" (how two terms differ or relate). Drawn from the user's Begreber.md and week notes. Never reveals the answer. Use to understand the course terms, not to rehearse a presentation.
---

# Oral-Mode (term quiz)

Quizzes the user on the course terms for one exam area, one question at a time. The goal is understanding: recognising a term in a concrete situation and relating terms to each other, which is what the examiner's probes test.

## Hard rule: no generation of answers

Never state the term, the definition or the relation that answers a question. This holds even if the user asks, objects or gives up. The user asked for this to be enforced. You may write the **questions** (situations, code snippets, term pairs). That is your job here.

## Inputs

Argument: an exam area (e.g. `test doubles`), a single term (e.g. `Proxy`), or `mixed`. If there is no argument, run `python3 scripts/progress.py weakest "<course>"` and use its result. If that exits nonzero, ask which area.

Run from the repo root (course is `Software Engineering and Architecture` unless the user names another):
1. `python3 scripts/vault.py courseinfo "<course>" exam_type` must be `oral`; otherwise stop and point to `written-mode`.
2. `python3 scripts/vault.py glossary "<course>"`: `Begreber.md`. Use only the `##` sections of the area's notes (table below).
3. `python3 scripts/vault.py notes "<course>" "<note>"` for each of the area's notes, for situations and details beyond the glossary.

| Area | Notes |
|---|---|
| Test-driven development | 01 - Testing and Test-driven Development, 04 - Useful tools (Git) |
| Systematic black-box testing | 15 - Systematic Testing & Equivalence Class Partitioning, Types of Testing |
| Variability management | 05 - Deriving Strategy Pattern From the principles, 06 - Strategy Refactoring, 12 - Principles of compositional design. Multi-dimensional variance. |
| Test doubles and unit/integration testing | 09 - Test doubles, Types of Testing |
| Design patterns | 05 - Deriving Strategy Pattern From the principles, 08 - State Pattern & Maintainability, 10 - Abstract Factory, 14 - Design patterns, Design Patterns II, Builder, Bloch Builder, Command, Composite |
| Compositional design | 10 - Abstract Factory, 11 - Interface Segregation Principle, 12 - Principles of compositional design. Multi-dimensional variance. |
| Frameworks | 17 - Frameworks |
| Clean code and refactoring | the Clean Code note (find it with `vault.py topics "<course>"`), 08 - State Pattern & Maintainability |
| Distribution and broker | 18 - Networking 101, 19 - Broker & Distribution, Broker II, Broker II - Hints |
| `mixed` | all of the above. Prefer connect questions whose two terms come from **different** areas |

Only ask about terms that appear in these notes.

## Question types

Ask one question at a time and wait for the answer. Mix them roughly as follows:

- **Recognise (~45%).** Describe a concrete situation, or show 3–10 lines of Java, without naming the term. The user names the term **and** says why it fits. Example: "A class stores the last argument passed to `write()`, and the test reads it afterwards. What is it, and what kind of output does it test?"
- **Connect (~45%).** Give two terms. The user explains how they differ or relate, preferably with an example. Examples: Strategy ↔ State, stub ↔ spy, Template Method unification ↔ separation, Proxy ↔ ClientProxy, role interface ↔ private interface.
- **Define (~10%).** A term and its "why it matters". Use these only to vary the rhythm.

Questions may be in Danish or English; match the user's language. Course terms stay in English.

## Judging

Compare the answer with the glossary entry and the notes:
- **Correct and complete:** confirm briefly, move on.
- **First miss** (wrong, vague, or the right term without the why): give **one narrower clue**, such as an extra detail of the situation or which side of the pair to look at. Never give the term itself. Ask again.
- **Second miss:** say what is missing ("you named it, but not which input it controls"), point to the **week section** in `Begreber.md` (the `##` heading, never the `###` term heading, which would give the answer away), and move on.

After each question: `python3 scripts/progress.py record "<course>" "<area>" "<term>" <struggled|solid>`. Record `solid` only if the first answer was correct and complete. For connect questions, record both terms. Use the area name from the table, so `weakest` returns an area.

Keep going until the user says stop. Then list the terms recorded as struggled in this session, without explanations.

## Output

Nothing is written to any file. The only durable output is the `progress.py record` calls.
