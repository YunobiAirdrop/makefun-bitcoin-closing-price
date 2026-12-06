# Bitcoin Closing Price on 7 December

[![Competition](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/YunobiAirdrop/makefun-bitcoin-closing-price/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/YunobiAirdrop/makefun-bitcoin-closing-price/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the make.fun bounty [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).

## The call

`main.py` writes this text to `/output/entry.txt`:

> BTC/USDT closes December 7 at $45,386 because the post-capitulation bounce off the $40,833 low runs into trapped supply at the $45,500 December 4 close and stalls just beneath it.

## Basis (Binance BTC/USDT daily candles, UTC, fetched 6 Dec 2026)

- Nov 25 – Dec 2: tight range, closes 58,935 – 60,577.
- Dec 3: crash day, close 52,853 (low 50,855) on 126,859 BTC volume.
- Dec 4: close 45,500, intraday low 42,000, on 126,344 BTC volume.
- Dec 5: close 43,079, capitulation low 40,833, on climax volume of 130,652 BTC.
- Dec 6 (early): 44,267 — first bounce day, holding above the 42,939 low.

The call: the relief bounce off the 40,833 capitulation low presses into the
first overhead supply — the 45,500 December 4 close — and stalls just beneath
it, so the December 7 daily close lands at $45,386.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
