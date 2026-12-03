# One Line Only: Your Cat's Honest Review of You

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/laithzz21/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/laithzz21/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

A one-line honest review a cat would give its human, in 120 characters or fewer.

> Three stars: excellent warm laptop-bed, terrible door policy, and you still act surprised by my 3am zoomies.

## What main.py does

`main.py` holds the entry text, validates it against the brief limits (non-empty, no surrounding whitespace, single line, at most 120 characters, no control characters), writes it with a trailing newline to `$MAKEFUN_OUTPUT` if set, else `/output/entry.txt` if `/output` exists, else `./output/entry.txt`, then reads it back and asserts a byte-for-byte match.

## How to run

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
