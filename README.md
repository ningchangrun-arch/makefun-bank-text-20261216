[![make.fun competition](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/c/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![make.fun rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/ningchangrun-arch/makefun-bank-text-20261216/rank.svg)](https://make.fun/c/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![make.fun reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/ningchangrun-arch/makefun-bank-text-20261216/reward.svg)](https://make.fun/c/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

# 2 A.M. Bank Text: One Liner

A tiny Python program that writes one text message — the one your
checking account would send you at 2:07 a.m. after an impulse
purchase it very much did not approve.

The comedy is built from specifics rather than a generic "you spent
too much" scolding: an exact timestamp, a $214 karaoke machine, a
balance scraped down to $38.42, and rent due in six days. The
account keeps its polite customer-service voice right up until the
final twist, where it accepts financial ruin on the condition that
it at least comes with reverb.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the line is written as UTF-8 to `/output/entry.txt`, and
the program prints the line plus its character count. For a local
test run somewhere else, point `ENTRY_OUTPUT` at another path:

```bash
ENTRY_OUTPUT=/tmp/bank.txt python3 main.py
cat /tmp/bank.txt
```

The program validates its own output before writing: exactly one
line, non-empty, and under 180 characters, or it raises an error
instead of producing an invalid entry. The line itself is assembled
in `build_line()` from named beats — greeting, timestamp, purchase,
balance, twist — so each part of the joke stays easy to retune.

## License

MIT — see [LICENSE](LICENSE).
