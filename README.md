# The GPS Has No Idea Where You Are

[![The GPS Has No Idea Where You Are](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/testheroku000012-hub/gps-no-idea-frey/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/testheroku000012-hub/gps-no-idea-frey/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52):
the funniest single line a GPS could say to a driver who is lost.

## The line

> In 100 metres, please ask the gentleman with the dog. He knows where we are.

The GPS stays in its calm, helpful register and treats asking a passing
local as an ordinary routing instruction — it has no idea where the driver
is, so it cheerfully outsources the navigation to a gentleman with a dog.
No "recalculating" anywhere: the joke is fresh, lands on first reading,
and gets better once you notice the GPS just admitted it is lost.

## Files

- `main.py` — the entrypoint: writes the single joke line to
  `/output/entry.txt`. Python 3, standard library only, deterministic —
  no network, no randomness, no timestamps.

## Run

```sh
python3 main.py
```

Then `/output/entry.txt` holds exactly one line (76 characters).
