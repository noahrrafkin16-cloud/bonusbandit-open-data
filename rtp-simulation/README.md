# RTP simulation: "Are Online Slots Rigged? An Engineer Explains RTP"

Code and figures behind the BonusBandit video of the same name. The slot is made up for
illustration. It is not any real game, and no operator's data is used.

## Files

- `rtp_sim.py`: the simulation. An eight-outcome paytable with a 96% return to player
  (RTP), 100,000 simulated players, 1,000 spins each, fixed random seed 2026 so every run
  gives the same numbers. Requires numpy.
- `results.json`: every figure the video quotes, written by `rtp_sim.py`.
- `make_charts.py`: draws the four charts in `charts/` from `results.json` and the
  per-player returns. Requires matplotlib.
- `charts/`: paytable, distribution of player returns, convergence toward RTP, and
  return by session length.

## Run it

```
python rtp_sim.py
python make_charts.py
```

## Headline results (from results.json)

- Average return across 100,000 players: 95.86%, against the 96% RTP.
- Median player return: 70.95%. About 74% of players finish below the RTP; about 25% finish ahead.
- The 1,000x jackpot carries about 30% of the RTP and lands about once in 3,509 spins.
- Over 1,000 spins, about 25% of players hit it at least once.

## License

Code in this folder: MIT. Figures and data: CC BY 4.0, like the rest of this repository.
Suggested attribution: BonusBandit (bonusbandit.win), RTP simulation.
