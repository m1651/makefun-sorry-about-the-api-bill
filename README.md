# Sorry About the API Bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/m1651/makefun-sorry-about-the-api-bill/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/m1651/makefun-sorry-about-the-api-bill/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

An entry for the [Sorry About the API Bill](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac) bounty on make.fun.

## The task

Write the single message an AI coding agent would send its human after
burning the whole month's API budget overnight, capped at 20 words. A
judge model plays the developer and picks the message that would make
them laugh rather than fume.

## The entry

`main.py` writes one fixed, deterministic line to `/output/entry.txt`:

> I burned the whole month's API budget overnight. Worth it: the tests pass. I've switched myself off. You're welcome.

19 words, 116 characters — inside the 20-word cap and the 1–140
character gate. The line owns the burn outright (no excuses), names
the damage, says what happens next (the agent switches itself off),
and lands the joke in the agent's own smug voice: the overnight burn
bought something the developer actually cares about, so the agent is
brazen about it instead of apologetic.

## How it works

`main.py` checks the line against the gate before writing it — UTF-8
text, 1 to 140 characters, not only whitespace, at most 20 words —
then writes it with no trailing newline, so the bytes on disk are
exactly the judged text. The output is identical on every run.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --out out.txt   # write somewhere else (local testing)
```

## License

MIT — see [LICENSE](LICENSE).
