# Contributing

Thanks for helping improve project-docs-skill! Bug reports, fixes, and reports of how the skill behaved in your agent are all welcome.

Have a question, idea, or want to share how you used it? Start a thread in [Discussions → General](https://github.com/prabhavjain2004/project-docs-skill/discussions/categories/general). Use issues for bugs and concrete change requests.

## How to contribute

1. **Fork** this repository and clone your fork.
2. Create a branch from `main`: `git checkout -b fix/short-description`
3. Make your change. The skill lives in `skills/project-docs/`:
   - `SKILL.md`: the main instructions
   - `references/`: the interview questions and document templates
   - `scripts/check_docs.py`: the ID and link checker (Python 3)
4. Test it by installing your copy of the skill in an agent (see the README) and running it on a real project.
5. Push to your fork and **open a pull request** against `main`. Say which agent you tested with.

For anything larger than a small fix, please open an issue or discussion first so we can agree on the approach before you spend time on it.

## Review and merging

- `main` is protected: nobody can push to it directly, and every change goes through a pull request.
- A PR needs an approving review from a maintainer before it can be merged, and all review conversations must be resolved.
- Only the repository owner and maintainers can merge.

## Guidelines

- Keep PRs focused on one change.
- Keep the plugin manifests in `.claude-plugin/` in sync if you rename or move the skill.
- By contributing, you agree your work is licensed under the [MIT License](LICENSE).
