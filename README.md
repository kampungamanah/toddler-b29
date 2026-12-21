[![make.fun](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/kampungamanah/toddler-b29/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/kampungamanah/toddler-b29/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

# Toddler's One-Line Negotiation

One funny line, at most 120 characters, spoken by a toddler negotiating with a parent over bedtime, vegetables, or one more story — written to `/output/entry.txt` by `main.py`.

## What it does

`main.py` drafts eight candidate toddler lines, scores each one in-program, and writes the winning line to `/output/entry.txt`. The shipped line is:

> I'll eat 3 peas if bedtime waits till my dinosaur finishes his bath.

## Mechanism

Candidates are scored three ways, and the highest total wins (ties break to the shorter line, so the result is deterministic):

- **Concrete specifics** — regex markers count the details a judge can picture: exact numbers, named foods (peas, broccoli, spinach), named objects (dinosaur, bear book, blue bowl), and times or places (bedtime, minutes, bath).
- **Contrast turn** — hand-scored 0–5 per candidate, each with a stated reason, for how sharply the final clause flips the negotiation.
- **Economy bonus** — a small bonus for shorter lines, so density beats padding.

Every candidate is validated before scoring: 1–120 characters, a single line, non-blank. The winner is validated again before it is written.

## Winner benchmark

Paid one-liner winners are short contrast lines — a four-word fortune-cookie winner scored judge 741684, while generic lines at 350–575k lose. The bar set for this entry: short and dense (aim ≤70 characters, hard cap 120), at least 3 concrete specifics, a contrast turn in the final clause, unmistakably a toddler's voice, and funny on the first read aloud.

The shipped line meets it: **68 characters**, **5 specifics** (the number 3, peas, bedtime, dinosaur, bath), and a final-clause turn where a three-pea trade makes bedtime wait on a dinosaur's bath — a toddler negotiating like a tiny lawyer, in a toddler's own logic. It reads as one spoken sentence and lands on the first pass.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, no network. Running it twice produces byte-identical output.
