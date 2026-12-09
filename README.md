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
