# Templates

Replace `<...>`. Delete sections that do not apply. For Large projects, `hld/`, `tech_approach/` and `ui_ux/` each hold `00-index.md` and `phase-<P>-<slug>.md` files with the same slugs. For Medium, use one file with the same headings.

## AGENTS.md
```markdown
# Project Guide: <name>

<Two sentences on the product.>

## Documentation map
| File | What it holds | ID format |
|---|---|---|
| docs/prd.md | What the product must do | `PRD_P.T.S` |
| <one row per file actually written> | | |

The same `P.T` is the same topic in every set.

## How to work
1. Pick the first unfinished task in docs/progress.md unless told otherwise.
2. Read every ID on its `Refs` line.
3. Inspect the existing code before changing it.
4. Build, test, update progress.
5. If the documents do not decide something, record it in docs/braindump.md.

## Project rules
Read docs/rules.md before starting any work, and follow it.
```
For Small projects with no rules file, put the rules in this section instead.

## CLAUDE.md (Claude Code only)
```markdown
@AGENTS.md
@docs/rules.md
```
Drop the second line if there is no rules file.

## docs/prd.md
```markdown
# <name>: Product Requirements
## Overview
**Problem:** ...
**Product:** ...
**Core workflow:** ...
**Users:** table
**Not in this release:** ...
## Phases
| Phase | Delivers |
---
# Phase <P>: <title>
## PRD_<P>.<T> <topic>
- **PRD_<P>.<T>.<S>** [Decided] <one requirement>
Acceptance: <observable check>
```

## HLD
```markdown
# HLD Phase <P>: <title>
## HLD_<P>.<T> <topic>
- **HLD_<P>.<T>.<S>** [Proposed] <decision>. *Because* <reason>.
```

## Tech approach
```markdown
# Tech Phase <P>: <title>
## Tech_<P>.<T> <topic>
- **Tech_<P>.<T>.<S>** <table, endpoint, job or constraint>
```

## UI/UX
Phase 0 holds global rules (tokens, screen states, accessibility). `ui_ux/design_progress.md` has a table: Screen, Refs, Design, Polish.
```markdown
# UI/UX Phase <P>: <title>
## UX_<P>.<T> <topic>
- **UX_<P>.<T>.<S>** <behaviour, layout or wording>
```

## docs/progress.md
```markdown
# Progress
Marks: `[ ]` Not Started, `[~]` In Progress, `[!]` Blocked, `[x]` Done.
## Overview
| Phase | Title | Status | Exit gate |
## Phase <P>: <title>
### <P>.<T> <topic>
Refs: `PRD_<P>.<T>`, `HLD_<P>.<T>`, `Tech_<P>.<T>`
Done when: <verifiable result>.
- [ ] <P>.<T>.1 <subtask>
```
For an existing codebase, mark work Done only after checking it in the code.

## docs/rules.md
```markdown
# Rules
## RULES_1 <area>
- **RULES_1.1** <rule>
```
Cover documentation upkeep, architecture boundaries, database changes, security and definition of done. Only rules that would change what an agent does.

## docs/braindump.md
```markdown
# Braindump
Nothing here is a requirement.
## Open questions
| # | Question | Default | Blocks |
## Assumptions not yet confirmed
| # | Assumption | Related |
## Ideas
- <YYYY-MM-DD> <idea>
```

## docs/glossary.md
```markdown
# Glossary
| Word | Meaning |
```
Only words that could be misread.
