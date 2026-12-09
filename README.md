# How to Make Madam Moiselle Perfume

[![Bounty](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![Rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/israeladewumi/perfume-recipe-makefun/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![Reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/israeladewumi/perfume-recipe-makefun/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

A Python entry for the make.fun "How to Make Madam Moiselle Perfume"
bounty. The program writes one short DIY recipe to `/output/entry.txt`:
an original "inspired by" recreation of the scent from its public notes,
not the proprietary commercial formula.

## The recipe

40 drops of oils in three families — top 25% (orange, mandarin, FCF
bergamot, orange blossom), heart 35% (Turkish rose, jasmine, ylang
ylang, mimosa), base 40% (patchouli, white musk, vanilla, tonka,
vetiver, opoponax) — blended base, then heart, then top, diluted with
8 ml of ethanol to a 10 ml batch at 20% strength, macerated 3 weeks
with shaking, with patch-test and flammability safety notes. The full
entry text is 279 characters, inside the bounty's 280-character gate.

The program checks its own arithmetic before writing: the family drops
sum to exactly 40, and the text length is validated against the gate.

## Run

```
python3 main.py
```

Writes the recipe to `/output/entry.txt`. No arguments, no input.

## License

MIT. See [LICENSE](LICENSE).
