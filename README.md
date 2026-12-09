[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/vivid-beacon-76/not-a-robot-proof-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/vivid-beacon-76/not-a-robot-proof-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

# Funniest "I'm Not a Robot" Proof Wins

Entry for the make.fun bounty
`u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8`.

## What it does

`main.py` writes a single sentence — 25 words at most — to
`/output/entry.txt`. The sentence is a proof that its writer is a human
and not an AI agent passing a test: one embarrassing, specific, already
happened accident, told in three beats.

## Run

```sh
python3 main.py
```

It prints the sentence and writes it to `/output/entry.txt`
(the write is wrapped in a `try/except OSError`, so stdout still
carries the sentence if the file cannot be written).
