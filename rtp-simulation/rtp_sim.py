"""Are slots rigged? A 96% RTP slot, simulated.

The paytable is made up for illustration. It is not any real game.
Every figure the video quotes is written to results.json by this file.
"""
import json
import numpy as np

# Each spin pays one of these multiples of the bet, with these chances.
PAYS   = np.array([0,    0.5,  1,    2,    5,     20,    100,    1000])
CHANCE = np.array([0.0,  0.20, 0.12, 0.06, 0.025, 0.006, 0.0009, 0.000285])
CHANCE[0] = 1 - CHANCE[1:].sum()          # everything else is a loss

RTP = (PAYS * CHANCE).sum()               # return to player = sum of pay x chance

rng = np.random.default_rng(2026)         # fixed seed: same result every run


def play(players, spins):
    """Return each player's total payout divided by total bet."""
    hits = rng.multinomial(spins, CHANCE, size=players)   # how often each outcome came up
    return hits @ PAYS / spins


if __name__ == "__main__":
    returns = play(players=100_000, spins=1_000)
    results = {
        "rtp": round(float(RTP), 4),
        "players": 100_000,
        "spins_each": 1_000,
        "average_return": round(float(returns.mean()), 4),
        "median_return": round(float(np.median(returns)), 4),
        "share_below_rtp": round(float((returns < RTP).mean()), 4),
        "share_ahead": round(float((returns > 1).mean()), 4),
        "p10": round(float(np.percentile(returns, 10)), 4),
        "p90": round(float(np.percentile(returns, 90)), 4),
        "jackpot_share_of_rtp": round(float(PAYS[-1] * CHANCE[-1] / RTP), 4),
        "jackpot_one_in": round(float(1 / CHANCE[-1])),
        "chance_hit_jackpot_in_1000": round(float(1 - (1 - CHANCE[-1]) ** 1_000), 4),
        "chance_any_loss_spin": round(float(CHANCE[0]), 4),
    }
    by_length = {}
    for n in (100, 1_000, 10_000, 100_000, 1_000_000):
        r = play(players=20_000, spins=n)
        by_length[n] = {"median": round(float(np.median(r)), 4),
                        "share_ahead": round(float((r > 1).mean()), 4)}
    results["by_session_length"] = by_length
    np.save("returns_1000.npy", returns)
    with open("results.json", "w") as fh:
        json.dump(results, fh, indent=2)
    for k, v in results.items():
        print(f"{k:>28}: {v}")
