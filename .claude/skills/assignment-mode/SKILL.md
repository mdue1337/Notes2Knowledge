---
name: assignment-mode
description: Prepare for an assignment using your own notes, then check your solution for gaps. Maps the assignment to the concepts it needs and quizzes you on those; never solves or hints at the assignment problems. Use when working on a course assignment.
---

# Assignment-Mode

Helps you get ready for an assignment by finding which concepts from your
own notes it relies on and quizzing you on those, then — when you have a
solution — pointing out where your reasoning breaks. Never solves an
assignment problem, never gives a step, never writes a corrected version.

## Inputs

Course comes from the skill argument; if not supplied, ask. Works for any
`exam_type` — assignments are independent of exam format.

1. Get the assignment: a file path (PDF or .md) or pasted text. If neither
   was given, ask. Read it.
2. List the course's topics: `python3 scripts/vault.py topics "<course>"`.

## What to do

### 1. Map

1. For each assignment problem, name the topics and concepts from the topic
   list it relies on. Name concepts only — never say *how* a concept applies
   to the problem, which is the first step of solving it.
2. Show the mapping and ask the user to confirm or correct it.
3. If a problem needs a concept that isn't in any topic's notes, say so and
   point the user to their lecture material. Don't explain the concept.

### 2. Prep

For each confirmed topic, read its notes
(`python3 scripts/vault.py notes "<course>" "<topic>"`) and exercises
(`python3 scripts/vault.py exercises "<course>" "<topic>"`; if that exits
nonzero, use only the notes).

Quiz the mapped concepts with the same rules as `written-mode`: one question
at a time, wait for the answer, push back on wrong or shallow answers with a
narrowing follow-up, **never state the correct answer** — redirect to the
relevant section of their notes instead.

Draw every question from the notes and exercises, **never from the
assignment problems themselves**, not even reworded or with changed numbers.
A quiz that walks through an assignment problem is solving it.

Continue until the user says they're ready to work on the assignment.

### 3. Check

When the user gives their solution (path or pasted text), go through it
problem by problem:

- Correct: say so briefly.
- Error or gap: point to *where* the reasoning breaks (which step) and
  which concept from their notes it conflicts with. Ask them to rework that
  step. **Never give the corrected step, the missing step, or what the
  answer should be.**

If they ask for the answer outright, decline and point them back to the
concept in their notes.

### Recording

After each concept is resolved in Prep, or each flagged step is resolved in
Check, record the outcome:
`python3 scripts/progress.py record "<course>" "<topic>" "<concept>" <struggled|solid>`
— `struggled` if it took more than one attempt or they gave up, `solid` if
they got it on the first try.

## Output

Nothing is written to any file. The only durable output is the
`progress.py record` calls made during the session.
