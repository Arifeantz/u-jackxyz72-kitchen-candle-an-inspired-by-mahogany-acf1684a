import os

TEXT = """Mahogany Teakwood, kitchen version: an original inspired-by blend from public notes only, not the proprietary formula.
One 240ml jar (75mm across), 200g fill: 186g soy container wax + 14g fragrance oils (7% of fill). Blend: rich mahogany 5.0g (warm polished wood, lead), black teakwood 4.5g (drier, darker), dark oak 3.0g (smoky depth), frosted lavender 1.5g (cool lift, small so woods lead) = 14.0g. Wick: one pre-tabbed CD12 cotton wick on a wick sticker, centred.
Weigh everything on a 0.1g scale. Melt wax in a heatproof jug in a simmering water bath, thermometer in, to 80C/176F; never direct heat. Off heat, cool to 65C/149F, add fragrance, stir gently 2 minutes so it binds. At 57C/135F pour slowly into the jar, tap sides to release bubbles, peg wick dead centre.
Cool undisturbed 24 hours, lid on, cure 10-14 days before first burn; trim wick to 5mm.
Safety: never leave it burning unattended; max 4 hours per burn, and stop for good when 10mm of wax remains.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
