[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/Kikuk00/makefun-u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/Kikuk00/makefun-u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![submissions](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/Kikuk00/makefun-u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/submissions.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

# The Excuse You Blurt Out After Wiping Production

> Good news: the deploy worked. Bad news: so did the DROP TABLE.

This is exactly the kind of thing a developer blurts out in the first second after deleting the production database: the brain reaches for the good news first, then the bad news catches up mid-sentence. The good-news/bad-news flip is the format every deploy engineer knows by heart, and the punchline is a real SQL statement — `DROP TABLE` — so any developer recognises the disaster instantly, and the laugh lands because the "success" and the catastrophe are the same event.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed string constant, writes it with a single trailing newline to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`), and validates it before and after writing: 1–140 characters, valid UTF-8, not whitespace-only, no leading/trailing whitespace except the trailing newline, no control characters, and exactly one line. The output is fully deterministic — the same line every run, with no network, no randomness, and no file reads.
