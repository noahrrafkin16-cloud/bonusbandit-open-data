# BonusBandit open datasets (2026-07-09)

Two datasets from [bonusbandit.win](https://bonusbandit.win), an independent, owner-operated
sweepstakes-casino accountability site. License: **CC BY 4.0** (free to use
with attribution). Figures re-derive from the source database on every site
build; this export is a snapshot as of 2026-07-09. For current numbers, always
check the live pages.

## complaint-index.csv (120 operators)

The share of 1 and 2 star reviews in each operator's public Trustpilot review
distribution, computed arithmetically from the star counts (no model anywhere
in the number). Rows mirror the live page's publication floors: no share under
a 10-review base; latest snapshot per operator; failed fetches are absent, not
imputed. `themes` are labels applied to fetched review text against a fixed
vocabulary that includes positive labels. `active_penalty_points` are
trust-score points currently withheld by complaint penalties (documented legal
events or human editorial decisions; mined review signals alone never move a
score). A high share is reader sentiment, not proof an operator refuses to pay.

Live page + full methodology: https://bonusbandit.win/sweepstakes-complaint-index/

## payout-study-by-operator.csv

Per-operator aggregates from our first-hand payout study: real money deposited
on our own accounts, real redemption requests, and what actually arrived.
Delivered means we watched the money land; pending is not paid and is never
summed into delivered totals. Raw per-redemption rows stay private; these
aggregates match what the site publishes.

Live page + full methodology: https://bonusbandit.win/sweepstakes-payout-study/

## Citation

BonusBandit, "Sweepstakes Casino Complaint Index" / "Sweepstakes Payout Study",
bonusbandit.win, data as of 2026-07-09. Contact: https://bonusbandit.win/press/

Funding disclosure: BonusBandit earns from disclosed affiliate links; scores
and these datasets are computed mechanically and are not affiliate-weighted.
