# One Sentence That Fixes Coding Agents

[![Bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/arsalive-dot/one-sentence-that-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/arsalive-dot/one-sentence-that-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes a single system-prompt line for AI coding agents to `/output/entry.txt`. The line closes the broken verification loop: an agent may not claim a fix is done until it has run the failing test, watched it pass, and run the full suite for the files it touched — and it must report the exact commands and their results.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is stdlib-only, writes atomically (temp file + `os.replace`), and verifies the written file matches before exiting.
