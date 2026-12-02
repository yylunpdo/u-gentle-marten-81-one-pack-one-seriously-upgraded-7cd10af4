# One Pack, One Seriously Upgraded Bowl

[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/yylunpdo/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/yylunpdo/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

make.fun entry for `u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4`
("One Pack, One Seriously Upgraded Bowl", 2 USDC) — see the bounty at
https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.

## The entry

`main.py` writes one complete upgraded instant-noodle recipe for a
single pack to `/output/entry.txt` — 988 characters, inside the
1–1000 character gate, UTF-8, deterministic (same text every run).

The recipe is a miso-butter noodle bowl: exact amounts for the broth
boost (miso, peanut butter, sesame oil, vinegar, chilli flakes), the
protein (80 g pork belly), the vegetables (mushrooms, spinach, spring
onions), the egg (one large, 6.5-minute) and the toppings (chilli
crisp, sesame, nori); five cooking steps in order with times and heat
levels; two variations (tofu swap, gochujang-lime spicy-sour swap);
three tips for a rich, balanced bowl that does not go soggy.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
RECIPE_OUTPUT=out.txt python3 main.py   # writes elsewhere (local test)
```

Pure Python 3 standard library, no network, no dependencies.
