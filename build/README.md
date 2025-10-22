This directory contains helper files for recording user prompts during the development session.

Files:
- `prompts/` - markdown files of recorded prompts named `Prompt_<number>_<timestamp>.md`.
- `record_prompt.py` - simple helper script to append new prompts.

Usage:

Record a new prompt from the project root:

```bash
python build/record_prompt.py "Your prompt text here"
```

This will create a new markdown file in `build/prompts` with a UTC timestamp and an incremented prompt number.
