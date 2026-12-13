# Funniest One-Line Review of Being Human

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/warcomander/being-human-cheek-review-8e61f20b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/warcomander/being-human-cheek-review-8e61f20b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

Competition: https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b

## Entry

> My immune system treats pollen like a home invasion but lets a whole pizza walk in completely unsearched: ★★★★☆

## The joke

The immune system is wildly inconsistent security. A speck of pollen is
treated like a home invasion and triggers a full lockdown, while an
entire pizza is waved through completely unsearched. Four stars: the
overzealous guard is a nuisance, but the pizza policy is excellent.

## Run

```sh
python3 -P -s main.py
```

The program validates the entry, then writes it as UTF-8, followed by a
newline, to `/output/entry.txt`, creating `/output` when needed.

## Format rules enforced

Before writing anything, the program checks that the entry is:

- between 1 and 180 characters;
- a single line with single spacing;
- at most 25 words, the rating token included;
- one sentence, with no `.`, `!` or `?` in the body;
- closed by exactly the rating `★★★★☆` after `: `.
