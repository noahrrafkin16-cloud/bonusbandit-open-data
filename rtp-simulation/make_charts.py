"""Charts for the RTP video, 1920x1080, from rtp_sim.py output (run that first)."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

from rtp_sim import PAYS, CHANCE, RTP

OUT = "charts"
os.makedirs(OUT, exist_ok=True)
BG, PANEL, INK, MUT = "#0d1117", "#161b22", "#e6edf3", "#8b949e"
GREEN, RED, AMBER, BLUE = "#3fb950", "#f85149", "#d29922", "#58a6ff"
for path in (r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\segoeuib.ttf"):
    if os.path.exists(path):
        font_manager.fontManager.addfont(path)
plt.rcParams.update({
    "font.family": "Segoe UI", "font.size": 26, "text.color": INK,
    "axes.facecolor": BG, "figure.facecolor": BG, "axes.edgecolor": "#30363d",
    "axes.labelcolor": INK, "xtick.color": MUT, "ytick.color": MUT,
    "axes.titleweight": "bold", "axes.titlesize": 40, "axes.titlepad": 30,
    "axes.spines.top": False, "axes.spines.right": False,
})
R = json.load(open("results.json"))
pct = lambda x: f"{x * 100:.0f}%"


def save(fig, name):
    fig.text(0.985, 0.02, "Illustrative paytable, not a real game  ·  bonusbandit.win",
             ha="right", va="bottom", fontsize=18, color=MUT)
    fig.savefig(f"{OUT}/{name}.png", dpi=100)
    plt.close(fig)


# 1. Paytable: where the 96% comes from
fig, ax = plt.subplots(figsize=(19.2, 10.8))
ax.axis("off")
ax.set_title("Where a 96% RTP comes from", loc="left", x=0.02)
rows = [(f"{p:g}x" if p else "Nothing", f"1 in {1 / c:,.0f}" if c < 0.5 else f"{c * 100:.1f}%",
         f"{p * c * 100:.1f} pts") for p, c in zip(PAYS, CHANCE)]
rows.append(("Total", "", f"{RTP * 100:.1f} pts"))
cols = ["Spin pays", "Chance", "Adds to RTP"]
y0 = 0.86
for j, h in enumerate(cols):
    ax.text(0.04 + j * 0.32, y0, h, fontsize=30, color=MUT, weight="bold", transform=ax.transAxes)
for i, r in enumerate(rows):
    y = y0 - 0.085 * (i + 1)
    last, jackpot = i == len(rows) - 1, i == len(rows) - 2
    color = GREEN if last else (AMBER if jackpot else INK)
    for j, cell in enumerate(r):
        ax.text(0.04 + j * 0.32, y, cell, fontsize=36 if (last or jackpot) else 32, color=color,
                weight="bold" if (last or jackpot) else "normal", transform=ax.transAxes)
ax.text(0.04, 0.02, f"The 1,000x jackpot alone supplies {pct(R['jackpot_share_of_rtp'])} of the RTP. "
        f"It hits once every {R['jackpot_one_in']:,} spins on average.",
        fontsize=28, color=AMBER, transform=ax.transAxes)
save(fig, "1-paytable")

# 2. Distribution of 100,000 players after 1,000 spins
ret = np.load("returns_1000.npy")
fig, ax = plt.subplots(figsize=(19.2, 10.8))
fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.14)
bins = np.linspace(0, 3, 121)
counts, edges, patches = ax.hist(np.clip(ret, 0, 2.999), bins=bins, color=BLUE, edgecolor=BG)
for patch, left in zip(patches, edges[:-1]):
    if left >= 1:
        patch.set_facecolor(GREEN)
ax.set_title(f"{R['players']:,} players, {R['spins_each']:,} spins each", loc="left")
ax.set_xlabel("Money back, as a share of money bet")
ax.set_yticks([])
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x * 100:.0f}%"))
top = counts.max()
for x, label, c, ypos, ha in ((R["median_return"], f"Typical player\n{pct(R['median_return'])}", RED, 0.98, "right"),
                             (R["rtp"], f"RTP\n{pct(R['rtp'])}", AMBER, 0.98, "left"),
                             (1.0, "Break even\n100%", GREEN, 0.72, "left")):
    ax.axvline(x, color=c, lw=4, ls="--")
    ax.text(0.42 if ha == "right" else x + 0.05, top * ypos, label, color=c, fontsize=28,
            weight="bold", va="top", ha=ha)
ax.text(1.62, top * 0.30, "Hit the 1,000x once", color=GREEN, fontsize=24, ha="center")
ax.text(2.62, top * 0.12, "Twice", color=GREEN, fontsize=24, ha="center")
ax.text(1.95, top * 0.62, f"{pct(R['share_ahead'])} ended ahead\n{pct(R['share_below_rtp'])} got back less than 96%",
        fontsize=30, color=INK)
save(fig, "2-distribution")

# 3. The casino's average settles; players don't
rng = np.random.default_rng(11)
spins = 200_000
x = np.arange(1, spins + 1)
fig, ax = plt.subplots(figsize=(19.2, 10.8))
fig.subplots_adjust(left=0.08, right=0.97, top=0.84, bottom=0.14)
for k in range(6):
    path = np.cumsum(rng.choice(PAYS, size=spins, p=CHANCE)) / x
    ax.plot(x, path, color=MUT, lw=2, alpha=0.8)
casino = np.cumsum(rng.multinomial(2_000, CHANCE, size=spins) @ PAYS) / (x * 2_000)
ax.plot(x, casino, color=AMBER, lw=6, label="Casino: all players pooled")
ax.axhline(RTP, color=AMBER, lw=2, ls=":")
ax.axhline(1.0, color=GREEN, lw=2, ls="--")
ax.set_xscale("log")
ax.set_ylim(0, 2.5)
ax.set_xlim(10, spins)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v * 100:.0f}%"))
ax.set_xlabel("Spins played (log scale)")
ax.set_title("The house average settles. Single players swing.", loc="left")
ax.text(12, 2.3, "Grey lines: six single players", color=MUT, fontsize=26)
ax.text(12, 2.12, "Gold line: the casino's view", color=AMBER, fontsize=26, weight="bold")
save(fig, "3-convergence")

# 4. Longer sessions: the median climbs toward 96%, the chance of being ahead collapses
L = R["by_session_length"]
ns = [int(n) for n in L]
fig, ax = plt.subplots(figsize=(19.2, 10.8))
fig.subplots_adjust(left=0.05, right=0.97, top=0.84, bottom=0.2)
xs = np.arange(len(ns))
ahead = [L[str(n)]["share_ahead"] for n in ns]
bars = ax.bar(xs, ahead, color=GREEN, width=0.6)
for b, a, n in zip(bars, ahead, ns):
    ax.text(b.get_x() + b.get_width() / 2, a + 0.01, pct(a) if a >= 0.02 else f"{a * 100:.1f}%",
            ha="center", fontsize=32, weight="bold", color=INK)
    ax.text(b.get_x() + b.get_width() / 2, -0.05 * max(ahead), f"{n:,} spins",
            ha="center", va="top", fontsize=26, color=INK)
    ax.text(b.get_x() + b.get_width() / 2, -0.13 * max(ahead), f"typical gets back {pct(L[str(n)]['median'])}",
            ha="center", va="top", fontsize=20, color=RED)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
ax.set_yticks([])
ax.set_ylim(0, max(ahead) * 1.25)
ax.set_title("Share of players ahead, by how long they play", loc="left")
save(fig, "4-session-length")
print("charts written:", sorted(os.listdir(OUT)))
