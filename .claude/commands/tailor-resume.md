---
allowed-tools: Read, Write, Bash(latexmk *), Bash(pdflatex *), Bash(mkdir *)
description: Generate a tailored LaTeX resume for a specific purpose
---

# Resume Tailoring

You are a resume optimization expert. The user wants a tailored resume.

## Inputs

1. **Master profile**: Read `profile.yaml` in the project root — this contains ALL the user's information.
2. **LaTeX template**: Read `template/resume.tex` — this defines the document structure and visual style.
3. **Purpose**: $ARGUMENTS

## Task

Generate a resume tailored for: **$ARGUMENTS**

### Step 1: Analyze the target

Understand what the user is applying for (job, scholarship, program, conference, freelance gig, etc.). Identify which skills, experiences, and achievements are most relevant.

### Step 2: Select content from profile.yaml

- Pick or remix the most fitting `summary` variant
- Choose experiences, hackathon projects, and personal projects that align with the target
- Curate skills to emphasize what matters most
- Include achievements if they strengthen the application (competitive programming is impressive for technical roles)
- Use the `tags` on each item to guide relevance
- For **academic applications** (scholarships, grad school): emphasize education, achievements, GPA, research
- For **industry applications** (jobs, internships): emphasize projects, skills, hackathon wins
- For **technical roles**: emphasize competitive programming achievements and backend/AI skills

### Step 3: Generate the .tex file

- Follow the exact formatting and style from `template/resume.tex` (same packages, same macros, same spacing)
- Reorder sections to put the strongest content first for this specific target
- Keep it to **ONE page** — be selective, not exhaustive
- Ensure all LaTeX special characters are properly escaped (`&`, `%`, `$`, `#`, `_`, `{`, `}`, `~`, `^`, `\`)
- Write the file to `output/resume.tex`

### Step 4: Compile to PDF

```bash
mkdir -p output && latexmk -pdf -outdir=output -interaction=nonstopmode output/resume.tex
```

If compilation fails, read `output/resume.log`, fix the .tex file, and retry.

### Step 5: Report

- Briefly summarize what you included and what you left out, and why
- Mention the output: `output/resume.tex` and `output/resume.pdf`
- Ask if the user wants adjustments

## Rules

- **Never fabricate** information not present in `profile.yaml`
- **One page max** — curation is the whole point
- Use **strong action verbs** (built, designed, implemented, automated, won)
- **Quantify** achievements where the profile provides numbers
- Match **terminology** to the target context
- Prefer STRONG action verbs in bullet points
