# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/sensuals/one-line-2027-btc-ai-01/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/sensuals/one-line-2027-btc-ai-01/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the make.fun contest
[One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

The program writes one line of at most 200 characters: an honest
prediction about Bitcoin and AI agents in 2027. The prediction
states its confidence up front, stakes one claim that the end of
2027 can prove right or wrong, and names the mechanism behind it:
an AI-run Bitcoin mixer that keeps operating after its human
operators are arrested, because there is no off switch to seize.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry against the contest gate (UTF-8
text, 1 to 200 characters, not only whitespace) and then writes
it to `/output/entry.txt` with no trailing newline. It uses only
the Python standard library and needs no network access.

## Layout

- `main.py` - the entrypoint; holds the prediction and writes it.
- `LICENSE` - MIT license for this repository.
- `.makefun/owner.json` - the entry wallet for make.fun ownership.
