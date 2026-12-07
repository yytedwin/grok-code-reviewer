#!/usr/bin/env python3
"""Grok Code Reviewer: structured Markdown review of a code file or diff.

Zero dependencies. Dry-run works without an API key; live mode calls the
xAI (Grok) API via its OpenAI-compatible endpoint using only urllib.
"""
import argparse, json, os, sys, urllib.request
from prompts import REVIEW_PROMPT

API_URL = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("GROK_MODEL", "grok-4.5")

CHECKLIST = [
    "Correctness: logic errors, off-by-one, unhandled edge cases, "
    "wrong assumptions about inputs",
    "Security: injection, unsafe deserialization, secrets in code, "
    "missing input validation, overly broad permissions",
    "Error handling: swallowed exceptions, missing timeouts/retries "
    "where the code depends on them, resource leaks",
    "Style & clarity: naming, dead code, duplicated logic, comments "
    "that disagree with the code",
    "Fixes: for each real finding, a concrete suggested change",
]

SECTIONS = ["Summary", "Correctness risks", "Security issues",
            "Style & clarity", "Suggested fixes"]


def call_grok(prompt: str, api_key: str) -> str:
    body = json.dumps({
        "model": DEFAULT_MODEL,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(API_URL, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    })
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"]


def is_diff(text: str) -> bool:
    return text.startswith("diff --git") or "\n@@ " in text


def dry_run(path: str, text: str) -> str:
    lines = text.splitlines()
    kind = "unified diff" if is_diff(text) else "code file"
    out = [f"# Code Review — {path}", "",
           f"- **Input:** {kind}, {len(lines)} lines",
           "- **Mode:** dry-run (no API call made)", "",
           "## Review scaffold", ""]
    for section in SECTIONS:
        out.append(f"### {section}")
        out.append("- [dry-run] The live review would fill this section "
                   "from the checklist below.")
        out.append("")
    out.append("## Checklist the live review applies")
    out.append("")
    for item in CHECKLIST:
        out.append(f"- [ ] {item}")
    out.append("")
    out.append("## Rules in force")
    out.append("")
    out.append("- Cite line numbers when possible")
    out.append("- Never invent APIs or library behaviour")
    out.append('- Say "insufficient context" instead of guessing')
    out.append("")
    out.append("## First lines of input (for reference)")
    out.append("")
    out.append("```")
    out.extend(lines[:10])
    if len(lines) > 10:
        out.append(f"... ({len(lines) - 10} more lines)")
    out.append("```")
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Grok Code Reviewer")
    ap.add_argument("path", help="code file or unified diff to review")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the review scaffold and checklist "
                         "without calling the API")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    try:
        with open(args.path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError as e:
        print(f"Cannot read {args.path}: {e}", file=sys.stderr)
        return 2

    if args.dry_run:
        result = dry_run(args.path, text)
    else:
        key = os.environ.get("XAI_API_KEY", "")
        if not key:
            print("XAI_API_KEY not set. Use --dry-run, or set the key.",
                  file=sys.stderr)
            return 2
        numbered = "\n".join(f"{i + 1}: {line}"
                             for i, line in enumerate(text.splitlines()))
        result = call_grok(REVIEW_PROMPT.format(
            filename=args.path, code=numbered), key)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Wrote {args.out}")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
