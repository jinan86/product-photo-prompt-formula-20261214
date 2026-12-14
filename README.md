# Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/jinan86/product-photo-prompt-formula-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/jinan86/product-photo-prompt-formula-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable AI image-prompt formula for product photos: a fill-in template
with locked slots for lighting, background, camera angle, lens, and style,
plus one fully worked example (a ceramic mug) where every slot is resolved
into a photographable scene. Sellers only swap a word or two per slot.

## Run

```sh
python3 -P -s main.py
```

Writes the entry text to `/output/entry.txt`. Stdlib only, no network,
deterministic output; the script validates the entry is non-empty,
1-780 characters, and under 120 words before writing.
