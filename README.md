# Grok Code Reviewer

A small CLI that asks Grok to review a code file (or a unified diff) and returns a structured Markdown review — with a hard rule: **cite line numbers, never invent APIs, and say "insufficient context" instead of guessing**.

I use it as a second pair of eyes on my own small tools before I commit them. It grew out of the same habit as my [miniapp-audit](https://github.com/yytedwin/miniapp-audit) project — a pre-launch security checklist for mini apps — applied here to everyday code review instead of release checks.

## Why this exists

LLM code reviews are only useful if they stay honest:

1. **Line numbers or it didn't happen** — every finding points at the exact lines it is about
2. **No invented APIs** — if a claim depends on library behaviour that isn't in the provided code, the review has to say so
3. **"Insufficient context" is a valid answer** — guessing about unseen code is worse than admitting the gap
4. **Fixed structure** — Summary / Correctness risks / Security issues / Style & clarity / Suggested fixes, every time, so reviews are easy to scan and compare

## What it does

```bash
# No API key needed — see the review scaffold and the checklist it applies
python3 reviewer.py path/to/file.py --dry-run

# With Grok (xAI API, OpenAI-compatible endpoint)
export XAI_API_KEY="xai-..."
python3 reviewer.py path/to/file.py
# ...or review a patch instead of a whole file:
git diff > change.patch && python3 reviewer.py change.patch
```

In live mode the file is sent with line numbers attached, and the model's reply is printed as Markdown (use `--out review.md` to save it).

## Why Grok

- Grok models via the xAI API for the review itself (long code context, structured output)
- Grok Build as the coding agent used to develop and iterate this tool

## Project structure

```
reviewer.py            # CLI entry point (zero dependencies, stdlib only)
prompts.py             # The review prompt encoding the honesty rules
examples/
  sample-review.md     # A real dry-run output, run on reviewer.py itself
```

## Roadmap

- [x] Dry-run mode (no key required)
- [x] Grok API mode (xAI endpoint, configurable model)
- [ ] Whole-directory mode with per-file reviews
- [ ] Optional SARIF export, like miniapp-audit already does

## 中文说明

一个用 Grok API 做代码审查的小命令行工具：输入代码文件或 diff，输出结构化的 Markdown 审查报告。规则和我其他工具一样诚实优先——必须标注行号、不许编造 API、上下文不足就直说，不猜。它和我的 miniapp-audit（小程序上线前安全检查）是同一条思路：发布/提交之前，先过一遍清单。

## License

MIT
