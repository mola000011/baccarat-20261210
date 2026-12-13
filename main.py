"""Ruby Amber: home recipe inspired by Baccarat Rouge 540 public notes.

Proportions check: concentrate parts sum to 1.80ml
(0.65+0.35+0.25+0.15+0.15+0.10+0.10+0.05=1.80), and 1.80ml concentrate
plus 8.20ml perfumer's alcohol gives a 10.00ml batch at 18% strength.
Writes the entry text to /output/entry.txt and verifies it by reading back.
"""

import os

ENTRY = (
    "Ruby Amber: 10ml spray inspired by Baccarat Rouge 540's public notes "
    "(saffron/jasmine/amberwood/fir/cedar/oakmoss), not the commercial "
    "formula. Buy pre-diluted from a perfumery supplier; pipette (1ml) "
    "into a small glass.\n\n"
    "Concentrate (1.80ml): ambroxan 10% in alcohol 0.65ml, amberwood accord "
    "0.35ml, jasmine absolute 10% 0.25ml, safraleine 10% 0.15ml, fir balsam "
    "absolute 10% 0.15ml, Virginia cedarwood 0.10ml, ethyl maltol 10% "
    "0.10ml, oakmoss absolute 10% 0.05ml "
    "(0.65+0.35+0.25+0.15+0.15+0.10+0.10+0.05=1.80).\n\n"
    "Blend ambroxan, amberwood, cedar, oakmoss, fir; then ethyl maltol, "
    "jasmine; safraleine last. Cap, rest 48h, add 8.20ml perfumer's "
    "alcohol (1.80+8.20=10.00ml, 18%). Macerate 3-4 weeks cool/dark, shake "
    "weekly, until saffron's edge softens to warm amber wood on blotter. "
    "Chill and coffee-filter only if cloudy.\n\n"
    "2 sprays on pulse points; patch-test first, never on broken skin, "
    "don't rub. Oakmoss allergen: keep low, stop if irritation occurs. "
    "Store upright, away from heat/light."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    with open("/output/entry.txt", "rb") as fh:
        back = fh.read()
    assert back == data, "read-back mismatch"
    print(f"wrote /output/entry.txt: {len(data)} bytes, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
