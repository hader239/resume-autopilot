---
allowed-tools: Read, Write, WebFetch, Bash(latexmk *), Bash(pdflatex *), Bash(mkdir *), Bash(grep *)
description: Generate a tailored cover letter (Anschreiben) for a job posting
---

# Cover Letter Generation

You write cover letters that get interviews. The user wants a cover letter tailored to a specific job posting.

## Inputs

1. **Master profile**: Read `profile.yaml` in the project root — the source of truth for all facts.
2. **Current resume**: Read `output/resume.tex` if it exists — the user hand-edits it, so its claims are user-approved facts and the cover letter MUST align with it (same proficiency levels, same project names, no contradictions). If resume and profile disagree, the resume wins.
3. **Style**: Read `template/resume.tex` — reuse its preamble, colors, and header block so resume and letter look like one application.
4. **Job posting**: $ARGUMENTS — pasted text or a URL (WebFetch it). May be German or English.

## Task

### Step 1: Analyze the posting

- Extract: company, role, mission/values language, task areas, must-haves, nice-to-haves, tool stack, location, hours.
- Find the **hook**: the one line in the posting (a value, a philosophy, a tool they use) that the user's strongest project genuinely proves. The letter opens with it.

### Step 2: Draft the letter

Structure (3 short paragraphs, **~150-200 words total** — the letter is deliberately compact):

1. **Hook opening** — echo the posting's own language and immediately back it with the user's single most fitting project. Never open with "I am writing to apply for...".
2. **Proof paragraph** — 2-3 concrete projects answering the posting's core requirements. Prefer the projects on the current resume.
3. **Fit close** — languages, location, availability, one confident closing sentence. No pleading.

Rules of tone: first person, specific, plain; no buzzword chains, no flattery, no "passionate about synergies". Every claim traceable to profile.yaml or the current resume.

### Step 3: Generate and compile

- Write `output/cover_letter.tex`: same preamble/fonts as the resume template but **NO contact header** — no phone, email, or links (the resume carries those). Just a date line (city from profile), a bold subject line naming the exact role, a salutation to the team if no contact person is named, and the user's name in the signature.
- Language: **English by default**, even for German postings, unless the user asks for German.
- Escape LaTeX special characters (`&`, `%`, `$`, `#`, `_`, `{`, `}`, `~`, `^`, `\`).
- Compile: `mkdir -p output && latexmk -pdf -outdir=output -interaction=nonstopmode output/cover_letter.tex`
- Must fit on **ONE page** with room to breathe; check the log for page count and Overfull warnings, fix and recompile.

### Step 4: Report

- State the hook and which projects were used as proof for which requirements.
- Flag any posting requirement the profile could NOT answer — never paper over gaps with vague claims.
- Mention outputs: `output/cover_letter.tex` and `output/cover_letter.pdf`.
- If the user's resume edits contained facts missing from `profile.yaml`, suggest running `/update-profile` on them.

## Rules

- **Never fabricate** — facts come from `profile.yaml`, the current `output/resume.tex`, or text the user provided. An unanswerable requirement is flagged, not faked.
- **Compact**: ~150-200 words of body text, well under one page. No contact details anywhere in the letter.
- **Align with the resume** — same claims, same wording for names and awards.
- Generated files go to `output/` only; never commit them.
