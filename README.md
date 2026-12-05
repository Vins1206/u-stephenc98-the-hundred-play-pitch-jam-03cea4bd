[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Vins1206/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Vins1206/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Hundred-Play Pitch Jam — The Forger's Gallery

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun: one original game pitch in exactly four lines, judged on replayability first, then originality, clarity and buildability.

## What it does

`main.py` (Python 3.13 standard library only, deterministic, no network) writes the pitch to `/output/entry.txt`:

> Name: The Forger's Gallery
>
> Hook: You forge masterpieces in a museum that is slowly learning your brushstrokes.
>
> Core loop: In the first thirty seconds you pick a wall, study the real painting, and lay your first forged stroke before the guard rounds the corner.
>
> Why replay: Every forgery you hang stays on the wall, so the guards grow warier and each wing demands a new trick, and the one painting you never dared to copy waits for your next run.

The replay hook is a real mechanic, not random levels: every forgery persists on the wall, the guards' suspicion grows across runs, and each wing forces a new trick — while the one painting you never dared to copy pulls you back.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
