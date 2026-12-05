# Viral AI One-Line Jokes

[![Bounty](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Hasanrdp/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Hasanrdp/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) bounty on make.fun: one original one-line joke, written as plain text to `/output/entry.txt` by a small deterministic Python program.

## The joke

> I trained an AI to do my job, and now it sends me performance reviews — last quarter it marked me 'redundant, but charming.'

124 characters, one line, no trailing newline. The role reversal is the punchline: the assistant becomes the manager, and the review it writes is both an insult and a compliment — the most honest performance review a worker can get from the machine that replaced them.

## How it works

`main.py` holds the joke as a single constant, verifies the exact bytes it is about to write against a pinned SHA-256 and byte count (126 bytes), and only then writes them to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Two runs produce byte-identical output.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Why this joke

It was picked by head-to-head pre-judging: twelve original candidates were judged against four of the strongest public entries with the house judge's own brief, first on a free proxy judge and then on a second free model. This one was the only candidate both models rated at or above even against the field, and the most consistent across the two — a sharp surprise (the AI becomes the boss), a true observation (AI doing jobs, performance reviews), and a clean punchline that needs no explanation.

## License

MIT. See [LICENSE](LICENSE).
