# project-docs-skill

A skill that interviews you about your product, challenges weak answers, and writes documentation an AI coding agent can build from.

See what the structure looks like: [project-docs-example](https://github.com/prabhavjain2004/project-docs-example)

> **Status:** early version. It has not yet been tested end to end in any of the tools below.

## Install

Copy the `skills/project-docs/` folder into your tool's skills folder.

| Tool | For one project | For all projects |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

Paths can change between versions, so check your tool's documentation if the skill does not appear.

For example, for Codex across all projects:

```bash
git clone https://github.com/prabhavjain2004/project-docs-skill.git
mkdir -p ~/.agents/skills
cp -r project-docs-skill/skills/project-docs ~/.agents/skills/
```

Claude Code users can instead install it as a plugin:

```
/plugin marketplace add prabhavjain2004/project-docs-skill
/plugin install project-docs@project-docs-skill
```

## Use

Ask: *"Help me document my new project."*

It reads your repository first, interviews you, proposes a size (small, medium or large), confirms the plan, writes the files and checks the IDs and links. The checker needs Python 3.

## License

[MIT](LICENSE)
