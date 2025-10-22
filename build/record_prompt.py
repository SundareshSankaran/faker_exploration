"""Helper to record prompts into /build/prompts with sequential numbering and UTC timestamps.

Usage:
    python build/record_prompt.py "Your prompt text here"

This will create a file like: /build/prompts/Prompt_002_20251022T000102.md
"""
import sys
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
PROMPT_DIR = ROOT / "build" / "prompts"
PROMPT_DIR.mkdir(parents=True, exist_ok=True)


def next_prompt_number():
    existing = list(PROMPT_DIR.glob("Prompt_*.md"))
    if not existing:
        return 1
    nums = []
    for p in existing:
        name = p.stem  # Prompt_001_YYYYMMDD...
        parts = name.split("_")
        if len(parts) >= 2 and parts[1].isdigit():
            nums.append(int(parts[1]))
    return max(nums) + 1 if nums else 1


def record_prompt(text: str):
    n = next_prompt_number()
    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    filename = PROMPT_DIR / f"Prompt_{n:03d}_{ts}.md"
    content = f"# Prompt {n:03d}\n\nTimestamp: {datetime.utcnow().isoformat()}Z\n\nOriginal prompt:\n\n> {text}\n"
    filename.write_text(content, encoding="utf-8")
    print(f"Saved prompt to {filename}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python build/record_prompt.py \"Your prompt text here\"")
        sys.exit(1)
    prompt_text = sys.argv[1]
    record_prompt(prompt_text)
