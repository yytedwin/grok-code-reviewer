# Code Review — reviewer.py

- **Input:** code file, 108 lines
- **Mode:** dry-run (no API call made)

## Review scaffold

### Summary
- [dry-run] The live review would fill this section.

### Correctness risks
- [dry-run] The live review would fill this section.

### Security issues
- [dry-run] The live review would fill this section.

### Style & clarity
- [dry-run] The live review would fill this section.

### Suggested fixes
- [dry-run] The live review would fill this section.

## Review areas

- Correctness
- Security
- Error handling
- Style & clarity
- Suggested fixes

## First lines of input (for reference)

```
#!/usr/bin/env python3
"""Grok Code Reviewer: structured Markdown review of a code file or diff.

Zero dependencies. Dry-run works without an API key; live mode calls the
xAI (Grok) API via its OpenAI-compatible endpoint using only urllib.
"""
import argparse, json, os, sys, urllib.request
from prompts import REVIEW_PROMPT

API_URL = "https://api.x.ai/v1/chat/completions"
... (98 more lines)
```
