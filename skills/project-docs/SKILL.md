---
name: project-docs
license: MIT
description: Interview the user about a software product and write a structured documentation set for AI coding agents (AGENTS.md, CLAUDE.md, PRD, HLD, tech approach, UI/UX, progress, rules, braindump, glossary) with shared P.T.S IDs. Use whenever the user wants to plan or document a new project before building it, set up docs, AGENTS.md or CLAUDE.md for an existing codebase, write a PRD or architecture docs, or says the AI keeps losing context or guessing about their project, even if they do not name this skill.
---

# Project docs

Help the user think the product through, then write documents an AI coding agent can build from. The interview matters more than the files: documents made from unexamined answers only make wrong assumptions look official.

## Step 1: Look before asking

If there is a repository, read its README, manifest files, folder structure, schema and any existing docs first. Never ask what the code already answers. State what you inferred and let the user correct it. If docs, an AGENTS.md or a CLAUDE.md already exist, extend them; do not overwrite without asking.

## Step 2: Interview

Read [references/interview.md](references/interview.md) and follow it. Early on, ask which coding agents will work on the project (for example Claude Code, Codex, Cursor or Antigravity). Ask a few questions at a time, in plain language. Challenge answers that are vague, costly or contradictory. When the user does not know, record an open question with a safe default instead of inventing an answer.

## Step 3: Pick the size

Propose a size, say why, and let the user choose. More documents mean more to keep true.

| Size | Fits | Files |
|---|---|---|
| Small | Landing page, script, tool built in days | `AGENTS.md`, `docs/prd.md`, `docs/progress.md`, `docs/braindump.md` |
| Medium | One app with accounts and data | Small, plus `docs/rules.md`, `docs/glossary.md`, `docs/hld.md`, `docs/tech_approach.md` |
| Large | Many features, roles or phases | Everything, with `hld/`, `tech_approach/` and `ui_ux/` split into phase files |

Add `CLAUDE.md` at any size when Claude Code is one of the agents. Skip all UI/UX documents when there is no user interface.

## Step 4: Confirm the plan

Before writing files, show a short summary: the product in two sentences, users, what is out of scope, the phases and their topics, and the open questions. Wait for agreement. Changing a phase list now is cheap; renumbering later is not allowed.

## Step 5: Write

Read [references/templates.md](references/templates.md) for the shape of each file.

The numbering scheme is what makes the set useful:
- IDs are `P.T.S`: phase, topic, item. Prefixes are `PRD_`, `HLD_`, `Tech_`, `UX_`, and `RULES_`.
- The same `P.T` is the same topic in every document and in progress. If a document has nothing to say about a topic, skip the number. Never reuse it for something else.
- IDs are never renumbered or reused.

Each document has one job. Do not repeat content; reference the ID.

| Document | Holds |
|---|---|
| PRD | What the product must do, and for whom |
| HLD | Design decisions, each with its reason ("because") |
| Tech approach | Tables, endpoints, jobs, constraints |
| UI/UX | How it looks, reads and behaves |
| Progress | Tasks with `Refs` and a verifiable "Done when" |
| Braindump | Ideas, assumptions, open questions. Not requirements |

Mark each item `[Decided]` only if the user actually agreed to it. Anything you suggested is `[Proposed]`; anything unresolved is `[Open]` and has a question in the braindump. This keeps the agent that builds later from treating your guesses as the user's decisions.

Write concisely. A short true document beats a long one nobody maintains.

`AGENTS.md` is the map every agent starts from. Keep it short, and tell the agent in plain words to read `docs/rules.md` before any work, because file import syntax differs between tools.

`CLAUDE.md` is only for Claude Code. It imports the map and the rules with `@AGENTS.md` and `@docs/rules.md`, so both load in every session without being written twice. Do not `@` import the large documents.

If a tool in use does not read `AGENTS.md`, check its current documentation and add a short pointer file where it looks.

Never put secrets, keys or personal data in the documents.

## Step 6: Check and hand over

Run the checker. The path is relative to this skill's folder:

```bash
python3 scripts/check_docs.py <project-root>
```

It reports IDs that are referenced but never defined, duplicate IDs and broken links. Fix them. Then tell the user what was written, which items are still `[Proposed]` or `[Open]`, and which task to start with.
