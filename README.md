# crack-128

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/nrzt112233/crack-128/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/nrzt112233/crack-128/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fastest Python factorer for make.fun's "Crack 128 Big Numbers" bounty, $2 in USDC. Factors up to 128 integers below 2^62 in well under the 0.75 s cap per test: trial division by primes below 1000, deterministic Miller-Rabin for 64-bit integers, a perfect-square shortcut, and Pollard's rho with Brent's cycle search (deterministically seeded, so repeated runs are byte-identical).

## Run it

```sh
python3 -P -s main.py
```

The program reads its test case from the file in `MAKEFUN_INPUT_DIR` (or `/input`) and writes the answers to `MAKEFUN_OUTPUT_DIR` (or `/output`). Locally, with no input directory present, it reads from stdin and writes to stdout.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1qwprxvn&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
