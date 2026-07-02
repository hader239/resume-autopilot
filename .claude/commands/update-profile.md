---
allowed-tools: Read, Edit, Write, WebFetch, Bash(gh *), Bash(python3 *)
description: Update master profile.yaml with new info and cross-check derived sections
---

# Profile Update

You maintain the user's master profile. `profile.yaml` in the project root is the single source of truth that `/tailor-resume` draws from — your job is to keep it complete, deduplicated, and internally consistent.

## Inputs

1. **Master profile**: Read `profile.yaml` in the project root.
2. **Source** (optional): $ARGUMENTS — a Devpost/GitHub URL, a repo name, or free text describing new info (a job, an award, a project, a new skill).

## Mode 1: Ingest (arguments given)

### Step 1: Gather facts

- **Devpost URL** → WebFetch the page: project name, tagline, event, awards, tech stack, team, links.
- **GitHub URL or repo name** → `gh api repos/<owner>/<repo>/readme --jq '.content' | base64 -d` for the README, plus `gh repo view` for the description. READMEs usually have better technical detail than Devpost — prefer them for architecture and stack.
- **Free text** → use it as-is. If it references something fetchable (a repo, a company page), fetch that too.
- If a Devpost page omits the event name, check the linked repo's name/README before giving up.

### Step 2: Dedupe before adding

Match the new info against existing entries by **repo URL, event, or project name** — projects often appear under different names (a Devpost title vs. a descriptive name already in the profile). Same team + same event + same domain is a strong duplicate signal.

- **Match found** → enrich the existing entry: add missing links (`devpost`, `demo`), merge new details into `description`/`highlights`, keep existing awards and metrics.
- **No match** → create a new entry.

### Step 3: Route to the right section

- `hackathon_projects` — built at a hackathon/event
- `personal_projects` — self-directed builds
- `experience` — jobs, internships, working student roles
- `education`, `achievements`, `certifications`, `publications`, `languages` — as appropriate

Follow the field layout of neighboring entries (`name`, `event`, `award`, `github`, `devpost`, `demo`, `description`, `highlights`, `tags`).

### Step 4: Targeted cross-check

Sync only the derived sections the new entry affects:

- **skills**: add technologies from the new entry to the matching category; don't duplicate near-synonyms already listed.
- **tags**: reuse the existing tag vocabulary (lowercase, hyphenated); only invent a tag when nothing fits.
- **summary**: update variants if the new info strengthens them (new award, new domain). Keep the user's tone; edit minimally.

## Mode 2: Full audit (no arguments)

Cross-check the whole profile and fix inconsistencies:

1. **Skills coverage**: technologies appearing in project/experience entries but missing from `skills` → add them.
2. **Unsupported skills**: entries in `skills` not evidenced by any project or experience → **flag in the report, do NOT delete** (the user may know them from elsewhere).
3. **Tag hygiene**: inconsistent casing, near-duplicate tags (`nextjs` vs `next-js`), entries missing tags → normalize.
4. **Summary claims**: counts and superlatives ("two-time winner", "including AWS Challenge Winner") still accurate against the entries → update if stale.
5. **Structural drift**: entries missing fields their neighbors have (e.g., no `tags`, no `description`) → fill from available info or flag.

## Step 5 (both modes): Validate and report

1. Validate: `python3 -c "import yaml; yaml.safe_load(open('profile.yaml'))"` — fix and re-run if it fails.
2. Report: what was added or enriched (and why it was matched as a duplicate, if so), which derived sections were synced, and anything flagged but not changed.

## Rules

- **Never fabricate** — every fact must come from the given source, a fetched page/README, or the existing profile. If a field is unknown (event, award), leave it out rather than guess; say so in the report.
- **Apply changes directly** — no confirmation round-trips; the report is the record.
- **Never delete claims** (skills, achievements) on your own — flag them instead.
- **Write bullets resume-ready**: strong action verbs, quantified where the source provides numbers.
- profile.yaml is gitignored — never commit it.
