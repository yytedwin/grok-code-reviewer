# Grok Code Reviewer

A small CLI that sends a code file (or a unified diff) to Grok and returns a structured Markdown review.

I use it as a second pair of eyes on my own small tools before I commit them. It is a companion to my [miniapp-audit](https://github.com/yytedwin/miniapp-audit) project — a pre-launch security checker for mini apps — applied here to everyday code review instead of release checks.

## What it does

```bash
# No API key needed — see the review scaffold and the areas it covers
python3 reviewer.py path/to/file.py --dry-run

# With Grok (xAI API, OpenAI-compatible endpoint)
export XAI_API_KEY="xai-..."
python3 reviewer.py path/to/file.py
# ...or review a patch instead of a whole file:
git diff > change.patch && python3 reviewer.py change.patch
```

The review comes back in five sections: Summary / Correctness risks / Security issues / Style & clarity / Suggested fixes. In live mode the file is sent with line numbers attached, and the model's reply is printed as Markdown (use `--out review.md` to save it).

## Why Grok

- Grok models via the xAI API for the review itself (long code context, structured output)
- Grok Build as the coding agent used to develop and iterate this tool

## Project structure

```
reviewer.py            # CLI entry point (zero dependencies, stdlib only)
prompts.py             # The review prompt
examples/
  sample-review.md     # A real dry-run output, run on reviewer.py itself
```

## Roadmap

- [x] Dry-run mode (no key required)
- [x] Grok API mode (xAI endpoint, configurable model)
- [ ] Whole-directory mode with per-file reviews
- [ ] Optional SARIF export, like miniapp-audit already does

## 中文说明

一个用 Grok API 做代码审查的小命令行工具：输入一个代码文件或 diff，输出一份 Markdown 审查报告，分摘要、正确性风险、安全问题、风格与清晰度、修复建议五节。我一般在提交自己的小工具之前先用它过一遍，顺手看看有没有漏掉的问题。它和我的 miniapp-audit（小程序上线前安全检查工具）是一类东西，都是提交前先检查一遍的小工具。

## License

MIT
