[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d) [![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/kunala23/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d) [![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/kunala23/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

# Your Fridge Writes Your Dating Profile

## What

An entry for the make.fun bounty "Your Fridge Writes Your Dating Profile".
`main.py` writes a single funny line — the dating profile a fridge would
write about its owner, based on what is inside it — to `entry.txt` in the
output directory. The line is 1–200 characters of UTF-8 text, as the
competition gate requires.

The joke maps three dating-profile clichés onto evidence only a fridge
would have: loyalty (a mystery container that has outlasted two
relationships), optimism (wilted kale), and preparedness (three open
mustards, zero actual food).

## Run

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt`. If the `MAKEFUN_OUTPUT_DIR` environment
variable is set, the file is written to that directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 -P -s main.py
cat /tmp/fridge-out/entry.txt
```

No dependencies beyond the Python 3 standard library. The output is
deterministic: every run writes exactly the same line.

## Test

Run the program twice into separate directories and compare:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out-1 python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out-2 python3 -P -s main.py
diff /tmp/fridge-out-1/entry.txt /tmp/fridge-out-2/entry.txt
python3 -c "import pathlib; t = pathlib.Path('/tmp/fridge-out-1/entry.txt').read_text(encoding='utf-8'); print(len(t), 'characters'); assert 1 <= len(t) <= 200 and t.strip()"
```

Both runs produce identical output within the 1–200 character gate.
