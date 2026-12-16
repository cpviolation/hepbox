---
name: handoff
description: Write or update a handoff for hepbox, a status report in docs/ that lets the maintainer or a new Claude Code session continue the work without the current conversation. Use when the user asks for a handoff, a status report, a summary to continue in a new chat, or to update an existing handoff after something changed (a merge, a release, a decision).
---

# Writing a handoff for hepbox

A handoff records where the work stands so that someone without this conversation
can continue it. It has two readers: the maintainer, and a new Claude Code
session that starts from the prompt at its end. Write for both: say exactly what
is done and what is not, and give the commands and numbers that let a reader
check it.

Earlier handoffs are in `docs/handoff_*.md`. Read the most recent one before
writing, both to continue from it and to match its form.

## Where it goes

- File: `docs/handoff_YYYYMMDD.md`, with today's date. When there are two on the
  same day, or the topic matters, add a suffix: `docs/handoff_20261203_hepbox.md`.
- If a handoff from today already exists and the user asks to update it after
  something changed, edit that file instead of making a new one.
- Keep the `handoff_` prefix: `exclude_docs` in `mkdocs.yml` keeps files named
  `handoff_*.md` off the docs site. A handoff named otherwise would be published.
- Handoffs are still public in the GitHub repository. Never put tokens,
  passwords, email addresses, private correspondence or anything the maintainer
  has said is confidential in a handoff.
- **Machine details do not go in a handoff.** The maintainer's machine (OS,
  toolchain and ROOT versions, local virtual environments, workarounds for
  local problems) is described in `CLAUDE.local.md` at the repository root,
  which git ignores through `.git/info/exclude` and Claude Code loads
  automatically. Update that file when you learn something new about the
  machine, with the date, and only refer to it from the handoff.

## Gather the facts first

Every statement about state must be checked now, not recalled from the
conversation. Things change between turns: the maintainer often merges PRs,
pushes tags or approves deployments while you work. Run what applies:

```bash
git status --short && git branch --show-current && git log --oneline -5
gh pr list --state open
gh pr list --state merged -L 10
gh issue list --state open
git tag --sort=-v:refname | head -5
gh release list -L 5
gh run list --workflow release.yml -L 3
gh workflow list --all
python scripts/bump_version.py --current
```

For PyPI, query the version directly. The project-level JSON
(`https://pypi.org/pypi/hepbox/json`) can lag behind for some minutes after an
upload; `https://pypi.org/pypi/hepbox/<version>/json` and the simple index do not.

```bash
curl -s https://pypi.org/simple/hepbox/ -H "Accept: application/vnd.pypi.simple.v1+json" \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['versions'])"
```

Check the state of any issue or PR an earlier handoff left open, and say what
became of it.

## Structure

Use these sections, in this order. Leave out a section that would be empty.

1. **Title**: `# Handoff: <what this period of work was about>, YYYY-MM-DD`.
2. **Audience and lineage** (a short paragraph): who it is written for, which
   handoff it follows, and which items from that one are now done, closed or
   still open. Correct anything in the earlier handoffs that is now wrong (for
   example a path).
3. **Status**: bullets, one per piece of work, each with its PR or issue number,
   saying what is merged, released, pending, or waiting for whom. If releases
   were involved, add a table with one row per version: tag, GitHub Release, PyPI.
4. **Next steps**: numbered, most urgent first. Say who does each step when it
   is not Claude (approvals, merges, settings only the maintainer can change).
   If nothing is pending, say so.
5. **Decisions taken**: what was decided and why, including options that were
   considered and rejected, so the next session does not reopen them.
6. **Files to know** (optional): a table of the files that matter for the next
   steps and what each does.
7. **Gotchas**: things about the project and its services that cost time and
   would again (CI, GitHub, PyPI, the release workflow). Problems specific to
   the maintainer's machine go in `CLAUDE.local.md` instead; if they block a
   next step, say so in one line and point there.
8. **Prompt for a new chat**: a quoted block, ready to paste, that names the
   repository path and GitHub repository, tells the session to read this
   handoff, says what to check first and what to do, and ends with the limits:
   do not merge, tag, bump the version or publish without asking.

## Writing rules

- Absolute dates (`2026-12-16`), never "today" or "yesterday".
- Name things exactly: PR and issue numbers, branch names, tags, run IDs,
  file paths, command lines.
- Say what was verified and how ("checked with ... on ...: 273 passed"), and
  say plainly what was not verified.
- Do not repeat what the repository already documents; point to it instead
  (for example "Releasing" in `docs/development.md`, `CHANGELOG.md`).
- Short bullets and tables over paragraphs. No narrative of the conversation:
  record the outcome, not how you got there.
- Plain, direct English. Spell the licence as "licence" in prose, as the
  existing docs do.

## Publishing it

A handoff is a documentation change and goes through a pull request like any
other:

1. Branch from an up-to-date `main` (for example `docs/handoff-YYYYMMDD`), or
   use the current branch if the user asks for the handoff to go with that work.
2. Commit only the handoff file. Handoffs do not need a changelog entry.
3. Push and open a PR, then wait for the `test` and `test (with ROOT)` checks.
4. Ask before committing or pushing unless the user already asked for it, and
   never merge the PR yourself: the maintainer merges.

When you hand it over, tell the user in one or two lines what the handoff says
is pending, and give the PR link.
