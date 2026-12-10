# Donut Duel: Recipes Go Head to Head

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/freehrdians-commits/donut-duel-recipe/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/freehrdians-commits/donut-duel-recipe/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the [Donut Duel: Recipes Go Head to Head](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) bounty on make.fun.

## The recipe

Pandan-Coconut Donuts — a yeasted donut with exact amounts, a step-by-step
method with times and temperatures, and a pandan-coconut glaze, written so a
beginner can cook from it. Makes 12.

## How it works

`main.py` (Python 3.13, standard library only) writes the recipe to
`entry.txt` in the output directory named by `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/donut-out python3 main.py
cat /tmp/donut-out/entry.txt
```
