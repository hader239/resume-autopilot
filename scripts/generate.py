#!/usr/bin/env python3
"""CLI fallback for resume generation outside Claude Code.

Usage:
    python scripts/generate.py "backend internship at fintech startup"
    python scripts/generate.py --prompt "DAAD scholarship application"

Requires ANTHROPIC_API_KEY environment variable.
"""

import argparse
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROFILE_PATH = PROJECT_ROOT / "profile.yaml"
TEMPLATE_PATH = PROJECT_ROOT / "template" / "resume.tex"
OUTPUT_DIR = PROJECT_ROOT / "output"


def call_claude(profile: str, template: str, prompt: str) -> str:
    """Send the profile + template + prompt to Claude, get back .tex content."""
    import anthropic

    client = anthropic.Anthropic()

    system_prompt = (
        "You are a resume optimization expert. Given a YAML profile and a LaTeX "
        "template, generate a tailored resume as a complete .tex file. "
        "Select only the most relevant content for the stated purpose. "
        "Follow the exact formatting and style from the template. "
        "Keep it to one page. Output ONLY the .tex content, no explanation."
    )

    user_message = (
        f"## Purpose\n{prompt}\n\n"
        f"## Master Profile (YAML)\n```yaml\n{profile}\n```\n\n"
        f"## LaTeX Template\n```latex\n{template}\n```\n\n"
        "Generate the tailored resume .tex file now."
    )

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        system=system_prompt,
        messages=[{"role": "user", "content": user_message}],
    )

    text = response.content[0].text

    # Strip markdown code fences if present
    if text.startswith("```"):
        lines = text.split("\n")
        lines = lines[1:]  # remove opening fence
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines)

    return text


def compile_latex(tex_path: Path) -> bool:
    """Compile .tex to .pdf using latexmk."""
    result = subprocess.run(
        [
            "latexmk",
            "-pdf",
            "-outdir",
            str(tex_path.parent),
            "-interaction=nonstopmode",
            str(tex_path),
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"LaTeX compilation failed:\n{result.stderr}", file=sys.stderr)
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description="Generate a tailored resume")
    parser.add_argument(
        "prompt",
        nargs="?",
        help='What to tailor for, e.g. "backend internship at fintech startup"',
    )
    parser.add_argument("--prompt", "-p", dest="prompt_flag", help="Alternative flag form")
    args = parser.parse_args()

    prompt = args.prompt or args.prompt_flag
    if not prompt:
        parser.error("Please provide a tailoring prompt")

    if not PROFILE_PATH.exists():
        print(f"Error: {PROFILE_PATH} not found", file=sys.stderr)
        sys.exit(1)
    if not TEMPLATE_PATH.exists():
        print(f"Error: {TEMPLATE_PATH} not found", file=sys.stderr)
        sys.exit(1)

    print(f"Loading profile from {PROFILE_PATH}...")
    profile = PROFILE_PATH.read_text()
    template = TEMPLATE_PATH.read_text()

    print(f"Asking Claude to tailor resume for: {prompt}")
    tex_content = call_claude(profile, template, prompt)

    OUTPUT_DIR.mkdir(exist_ok=True)
    tex_path = OUTPUT_DIR / "resume.tex"
    tex_path.write_text(tex_content)
    print(f"Written: {tex_path}")

    print("Compiling PDF...")
    if compile_latex(tex_path):
        print(f"Done! Output: {OUTPUT_DIR / 'resume.pdf'}")
    else:
        print("PDF compilation failed. Check output/resume.tex for errors.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
