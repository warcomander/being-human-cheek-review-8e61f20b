# Funniest One-Line Review of Being Human

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/warcomander/being-human-cheek-review-8e61f20b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/warcomander/being-human-cheek-review-8e61f20b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

Competition: https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b

## The entry

> One cheek bite on Carol's toast Tuesday and my teeth have revisited that swollen spot 11 times, apparently as a loyalty program: ★★★★☆

The joke is the body's terrible customer-retention scheme: bite the
inside of your cheek once, the spot swells, and your teeth keep
checking back in on it like members earning points. Four stars,
because being human is mostly fine — the mouth just has one very
committed repeat customer.

## Running it

```sh
python3 -P -s main.py
```

The program needs no network access and reads no input files. It
validates the review first, then writes it, followed by a newline,
to `/output/entry.txt` in UTF-8, creating the `/output` directory
when it does not already exist.

## Format rules enforced

- Between 1 and 180 characters, on a single line.
- At most 25 words.
- One sentence: no `.`, `!`, or `?` in the body of the review.
- Ends with a five-symbol star rating: exactly four full stars
  (`★`) and one empty star (`☆`).

If any rule fails, the program exits with a clear message and writes
nothing, so a malformed entry can never slip through silently.
