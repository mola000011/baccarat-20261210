#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt.

Standard library only, deterministic, no inputs and no network.
The recipe is an original inspired-by blend from the public notes.
Proportions check: 0.65+0.35+0.25+0.15+0.15+0.10+0.10+0.05 = 1.80 ml
concentrate; 1.80 + 8.20 ml perfumer's alcohol = 10.00 ml (18% blend).
"""

import os

ENTRY = "Ruby Amber, an original inspired-by home blend (not the commercial formula). Buy pre-diluted materials from a perfumery supplier; measure with 1ml pipettes into glass.\nFor 10ml spray, blend 1.80ml concentrate: ambroxan 10% in alcohol 0.65 (ambergris), amberwood accord 0.35, jasmine absolute 10% 0.25, safraleine 10% 0.15 (saffron), fir balsam absolute 10% 0.15, Virginia cedarwood 0.10, ethyl maltol 10% 0.10 (sugar-cane sweetness), oakmoss absolute 10% 0.05.\nOrder: ambroxan, amberwood, cedar, oakmoss and fir first; then ethyl maltol and jasmine; safraleine last. Cap, rest 48 hours, add 8.20ml perfumer's alcohol (1.80+8.20=10ml, 18% blend). Macerate 3-4 weeks cool and dark, shaking weekly; it is settled when the saffron edge softens into warm amber wood on a blotter. Chill and coffee-filter only if cloudy.\nWear 2 sprays on pulse points, never broken skin; do not rub. Patch-test first; oakmoss is an allergen, so keep it low and stop if irritated. Store upright away from heat and light."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    with open("/output/entry.txt", "rb") as fh:
        assert fh.read() == data


if __name__ == "__main__":
    main()
