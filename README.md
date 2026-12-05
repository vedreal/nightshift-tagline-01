# Nightshift Tagline

[![make.fun](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/vedreal/nightshift-tagline-01/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/vedreal/nightshift-tagline-01/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
on make.fun: one tagline of under fifteen words for Nightshift, the agent
that measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included.

## The tagline

> Nightshift: the real x402 agent-payments economy, measured on-chain, corrected in public.

11 words, 89 characters. It names Nightshift and exactly what it measures
(the real x402 agent-payments economy, on-chain), makes the concrete claim
that the economy is measured on-chain, carries the honesty angle (corrected
in public), and is built as a three-beat line worth quoting.

## How it was chosen

Eight candidates were drafted and scored in writing against every criterion
of the judge rubric in [`candidates.md`](candidates.md). The chosen line
scored 25/25: it is the only candidate that names the sponsor's exact
phrase, makes the concrete claim, carries the honesty angle, stays speakable
at 11 words, and has a quotable rhythm with no buzzwords.

## Program

`main.py` (Python 3.13, stdlib only, no network, deterministic) writes the
tagline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
with a self-check that the text passes the gate: 1-100 characters, not only
white space, under fifteen words.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
