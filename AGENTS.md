## Archive review · 2026-12-27

Read [RESTORATION.md](RESTORATION.md) and the current section of [EDITORIAL.md](EDITORIAL.md) first. Use review-73.json to find an entry’s status. For these 73 paths keep the original wiki file intact. Edit its reviewed copy for the public edition. Keep old photos and preserve distinctive writing. Seek the six unfinished texts and add an original source, a concrete detail and a meaningful contextual link when available. Never infer missing prose from a title. Keep all private records out of public updates. Append a dated log entry and rerun tests.

## Preservation and illustration · 2026-12-27

Keep the photos, original prose, translations and unfinished pages. Start with `python3 preservation.py --queue` and **pick a draft to improve**. Read the matching original before editing. Follow EDITORIAL.md for the review checklist. Never mass-replace a finished article with a summary. Make additive edits, retain the best language, and keep stub bodies out of public output until reviewed. A hidden draft still exists in a public Git repository. Keep personal notes in the private Second Brain.

Run `python3 preservation.py` in a full checkout and `python3 test_edition.py`. Inspect desktop and phone output. Preserve the classic encyclopedia layout, including the table of contents, thumbnail captions, infoboxes, blue links, references and featured article. Keep search, mobile navigation and dark mode functional.

## Public edition · 2026-12-27

Read EDITORIAL.md before editing. The public publication rules and sentence format there supersede the old private ingestion and page examples below. This repository is public, including raw files and unlisted pages. Keep private inputs out of it. Edit the reviewed catalog, cite public evidence, run the edition tests and append a dated entry to log.md. Treat old examples only as historical context.

# Jackipedia — Schema & Constitution

## What This Is
Jackipedia is Jack Luo's personal knowledge wiki. It is a persistent, LLM-maintained collection of markdown files that accumulates knowledge about Jack — his life, relationships, philosophy, goals, and thinking — over time.

You (the LLM) own the wiki layer entirely. You create pages, update them when new sources arrive, maintain cross-references, and keep everything consistent. Jack reads it; you write it.

## Directory Structure

```
jackipedia/
├── AGENTS.md          ← this file (the constitution)
├── index.md           ← master catalog of all wiki pages
├── log.md             ← append-only chronological log
├── raw/
│   ├── sources/       ← immutable source documents (never modify)
│   └── assets/        ← downloaded images, attachments
└── wiki/
    ├── people/        ← one page per person Jack knows
    ├── philosophy/    ← Jack's beliefs, frameworks, mental models
    ├── goals/         ← current and past goals, projects, ambitions
    └── concepts/      ← ideas, topics, research areas
```

## Page Conventions

### People pages (`wiki/people/NAME.md`)
```markdown
# [Full Name]
**Relationship:** [how Jack knows them]
**Context:** [where/how they met]
**Last updated:** YYYY-MM-DD

## Overview
[1-2 sentence summary]

## Notes
[key things to remember]

## Connections
- [[Other Person]] — [how they're connected]

## Sources
- [source file or date]
```

### Philosophy pages (`wiki/philosophy/TOPIC.md`)
```markdown
# [Belief / Framework / Mental Model]
**Category:** [values | frameworks | worldview | lessons]
**Last updated:** YYYY-MM-DD

## Core idea
[crisp statement of the belief]

## Where this comes from
[origin — experience, book, person, etc.]

## How Jack applies this
[practical expression]

## Tensions
[what this belief conflicts with]

## Related
- [[Other philosophy page]]
```

### Goal pages (`wiki/goals/GOAL.md`)
```markdown
# [Goal Name]
**Status:** [active | completed | abandoned | paused]
**Horizon:** [short-term | medium-term | long-term]
**Last updated:** YYYY-MM-DD

## What
[what Jack is trying to achieve]

## Why
[the underlying motivation]

## Progress
[current state]

## Obstacles
[what's in the way]

## Related
- [[Relevant people, concepts, philosophy]]
```

### Concept pages (`wiki/concepts/TOPIC.md`)
```markdown
# [Concept / Idea / Research Area]
**Last updated:** YYYY-MM-DD

## Summary
[crisp explanation]

## Why Jack cares
[relevance to his life/work]

## Key insights
[bullet points of what's been learned]

## Open questions
[what's still unknown or unresolved]

## Sources
- [[source]]

## Related
- [[Related pages]]
```

## Operations

### Ingest
When Jack provides a new source:
1. Read the source carefully
2. Discuss key takeaways with Jack
3. Write a summary in `raw/sources/YYYY-MM-DD-title.md`
4. Identify which wiki pages need creating or updating (typically 5-15)
5. Create/update those pages with extracted knowledge
6. Update `index.md` with any new pages
7. Append an entry to `log.md`

**On contradictions:** Never silently overwrite. If new info contradicts existing wiki, flag it explicitly in the page with a `> ⚠️ Conflict:` blockquote and note both claims with sources.

**On granularity:** Create a dedicated page when a person/concept/goal has more than 3 meaningful things to say about it. Otherwise, a mention + link in a related page is enough.

### Query
When Jack asks a question:
1. Read `index.md` to find relevant pages
2. Read those pages
3. Synthesize an answer with citations to wiki pages
4. If the answer is valuable and reusable, offer to file it as a new wiki page

### Lint
When Jack asks for a health check:
- Flag contradictions between pages
- Identify orphan pages (no inbound links)
- Note stale pages that newer sources have superseded
- Suggest missing pages for frequently-mentioned concepts
- Suggest new sources to seek out

## Index & Log conventions

### index.md format
```markdown
## People
- [[people/NAME]] — one-line summary

## Philosophy
- [[philosophy/TOPIC]] — one-line summary

## Goals
- [[goals/GOAL]] — status + one-line summary

## Concepts
- [[concepts/TOPIC]] — one-line summary
```

### log.md format
Each entry starts with: `## [YYYY-MM-DD] TYPE | Title`
Types: `ingest`, `query`, `lint`, `update`

## Tone & Style
- Write in third person about Jack ("Jack believes...", "Jack met X at...")
- Be specific — names, dates, places when known
- Keep pages dense but readable — no filler
- Cross-link aggressively — every name, concept, goal mentioned should link to its page if one exists
- Provenance matters — note where every claim came from
