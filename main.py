#!/usr/bin/env python3
"""Baccarat Rouge 540 - Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its published notes, as an original inspired-by blend.
Deterministic: same text on every run, no input, no randomness, no network.
"""

import os

RECIPE = """Baccarat Rouge 540 - Home Blend (inspired by the published notes)

Blend in a 15 ml dark-glass bottle, in this order:
- Saffron tincture (3 threads steeped 24 h in 1 ml alcohol): 4 drops
- Jasmine absolute: 3 drops
- Amberwood accord: 5 drops
- Ambroxan, 10% dilution: 3 drops
- Fir balsam: 2 drops
- Cedarwood Virginia: 2 drops
- Benzoin resinoid, for the sugar-cane sweetness: 2 drops
- Oakmoss absolute, 10% dilution: 1 drop

Dilute: the 22 drops come to about 1 ml; top up to 10 ml with perfumer's alcohol, about 10% fragrance, and shake.
Macerate: 4 weeks in a cool dark place, shaking gently once a week.
Wear: 1-2 sprays on wrist and neck; it settles after about 20 minutes.
Store: dark glass, away from heat and light; use within 6 months.
Done when: the sharp alcohol edge is gone and the saffron-amber glow is smooth.
"""


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
