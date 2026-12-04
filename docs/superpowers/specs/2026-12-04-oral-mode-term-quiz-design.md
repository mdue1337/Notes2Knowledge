# Oral-Mode as Term Quiz — Design

## Why

The user practises presenting with `mock-exam`. Separately, they want to *understand the course terms*: recognise a term in a concrete situation and relate terms to each other. The examiner's probes test exactly this. They won't use the old Feynman explain-back `oral-mode`, so it is replaced. `mock-exam` covers explaining whole topics.

## Approaches

- **Rewrite `oral-mode` in place (chosen).** Same name and the same `exam_type: oral` gate. The user asked to modify it.
- New `term-quiz` skill next to the old `oral-mode`. Rejected: it keeps a mode the user won't use.

## Design

- **Input:** an exam area, a single term, or `mixed`. With no input, the area comes from `progress.py weakest`.
- **Source:** `Begreber.md` (new read-only `vault.py glossary`), filtered to the area's `##` sections, plus the area's notes. `find_topic_note` now also finds course-root notes such as `Types of Testing`. The area→notes table lives in the SKILL.md.
- **Question mix:** recognise ~45% (situation or code → term + why), connect ~45% (two terms → difference or relation; `mixed` pairs terms from different areas), define ~10%.
- **Misses:** the first miss gets one narrower clue. The second names what is missing and points to the `##` week section in `Begreber.md`, never to the `###` term heading. The answer is never stated, even on request.
- **Progress:** one `progress.py record` per term, with topic = area.
