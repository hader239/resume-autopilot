# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**resume-autopilot** — automatically tailor LaTeX resumes for any occasion using Claude.

## Architecture

- `profile.yaml` — master YAML file with ALL user info (education, experience, skills, projects, achievements, etc.)
- `template/resume.tex` — LaTeX template defining document structure and visual style
- `.claude/commands/tailor-resume.md` — the `/tailor-resume` slash command
- `.claude/commands/update-profile.md` — the `/update-profile` slash command (add new info to `profile.yaml`, cross-check derived sections)
- `scripts/generate.py` — CLI fallback for use outside Claude Code (requires `ANTHROPIC_API_KEY`)
- `output/` — generated .tex and .pdf files (gitignored)

## Workflow

User runs `/tailor-resume <purpose>`. Claude reads `profile.yaml` and `template/resume.tex`, selects relevant content, generates `output/resume.tex`, and compiles to `output/resume.pdf`.

## Commands

```bash
# Slash commands (in Claude Code)
/tailor-resume <purpose>   # e.g. /tailor-resume backend internship at fintech startup
/update-profile <source>   # e.g. /update-profile https://devpost.com/software/xyz — or no args for a full audit

# CLI fallback
python scripts/generate.py "<purpose>"

# Manual LaTeX compilation
latexmk -pdf -outdir=output output/resume.tex
```

## Rules

- NEVER fabricate information not present in `profile.yaml`
- Generated files go to `output/` only
- Resume must fit on ONE page
