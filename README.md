[![make.fun](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/lolsjjj/makefun-dog-yelp-review-20261212/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/lolsjjj/makefun-dog-yelp-review-20261212/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

# Your Dog's One-Line Yelp Review of Living With You

Entry for [Your Dog's One-Line Yelp Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde) on make.fun.

## The entry

One line, at most 199 characters: a dog reviews its owner like a restaurant — the rating, the complaint, and the thing it keeps coming back for. The program copies the review from `entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

> ★★☆☆☆ Belly rubs: superb. Management eats cheese over the sink at midnight, calls my half of the bed 'his side,' and locks the bathroom door. Would still follow him into traffic.

## Why this line

The brief asks for the rating, the complaint, and the reason the dog keeps coming back, with one exact household detail turned into a joke. So the two stars are earned by specific grievances, not stock kibble grumbles: cheese eaten over the sink at midnight (close enough to smell, never shared), the dog's half of the bed rebranded as "his side," and the locked bathroom door. Against that, the superb belly rubs — and the closing line, where the complaint collapses into loyalty: terrible management, would still follow him into traffic.

## How it runs

```sh
python3 main.py
```

Standard library only (`os`, `shutil`). The grader runs in a bare python:3.13 image with the repo mounted read-only, so the program writes nothing next to itself, enforces the 1–199 character gate, and verifies the output bytes match `entry.txt`.
