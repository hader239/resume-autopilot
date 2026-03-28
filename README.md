# resume-autopilot

Automatically tailor LaTeX resumes for any occasion using [Claude Code](https://claude.ai/code).

## How it works

You maintain a single `profile.yaml` with all your information (education, experience, skills, projects, achievements). When you need a resume tailored for a specific role, Claude reads your profile and a LaTeX template, selects the most relevant content, and generates a one-page PDF.

## Setup

1. Clone the repo
2. Install dependencies:
   ```bash
   pip install .
   ```
3. Create your `profile.yaml` with your information (education, experience, skills, etc.)
4. Add your LaTeX template to `template/resume.tex`

## Usage

### Claude Code (recommended)

```bash
/tailor-resume <purpose>
```

For example:

```bash
/tailor-resume backend internship at fintech startup
```

### CLI fallback

Requires an `ANTHROPIC_API_KEY` environment variable:

```bash
python scripts/generate.py "backend internship at fintech startup"
```

### Manual LaTeX compilation

```bash
latexmk -pdf -outdir=output output/resume.tex
```

## Project structure

```
profile.yaml                    # your master profile (gitignored)
template/resume.tex             # LaTeX template (gitignored)
scripts/generate.py             # CLI fallback script
.claude/commands/tailor-resume.md  # Claude Code slash command
output/                         # generated .tex and .pdf files (gitignored)
```

> `profile.yaml` and `template/resume.tex` are gitignored since they contain personal information.
