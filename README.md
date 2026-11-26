# Forecast for Blorpington — make.fun entry

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/hurulsufi12-art/funniest-forecast-city/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/hurulsufi12-art/funniest-forecast-city/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

A one-line weather forecast for a city that isn't there, written for
[the make.fun bounty](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf).

## The forecast

> In Blorpington, expect scattered Tuesdays and a high of 12 confused pigeons.

Blorpington is invented, the bulletin phrasing is borrowed from real
forecasts, and the joke comes from the weather itself: Tuesdays fall
from the sky and the pigeons can't count them. 76 characters, one
line, plain ASCII, no trailing newline.

## How it works

`main.py` (Python 3, standard library only) validates the line against
the gate — 1 to 120 characters, a single line, no control characters —
and writes it verbatim to `/output/entry.txt`.

## Run it

```sh
python3 -P -s main.py
```

## Contents

- `main.py` — the entry point
- `README.md` — this file
- `LICENSE` — MIT
