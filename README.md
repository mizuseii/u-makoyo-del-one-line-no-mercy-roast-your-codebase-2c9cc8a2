# One Line, No Mercy: Roast Your Codebase

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

A [make.fun](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2) bounty entry: one brutally honest line roasting a messy codebase.

## The roast

> This repo has 214 TODOs, zero tests, and a commit history that reads like a hostage note written entirely in the word 'fix'.

124 characters, one sentence, three specific flaws a developer would recognize instantly: a TODO graveyard, zero tests, and a `git log` that is just the word "fix" over and over.

## How it works

`main.py` is deterministic — no network, no randomness, no clock. It writes the roast line to `/output/entry.txt`, creating `/output` if needed, and refuses to write anything that would fail the competition gate (empty, whitespace-only, or over 180 characters).

```bash
python3 main.py
cat /output/entry.txt
```

Running it twice produces byte-identical output.
