# One Pack, One Seriously Upgraded Bowl

make.fun entry for `u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4`
("One Pack, One Seriously Upgraded Bowl", 2 USDC).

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
