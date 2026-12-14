"""One reusable product-photo prompt formula, plus the mug filled in."""

import os

ENTRY = """FORMULA: "Studio e-commerce photo of [product+material+colour+finish], [composition: centred/rule-of-thirds, headroom], [background: seamless white/pastel/lifestyle surface], [angle: 45-degree hero/flat-lay/macro], [lighting: softbox upper-left/window/backlight], [shadow: soft/contact], [lens/aperture: 85mm f/8, 50mm f/5.6], [style: minimal/luxury/playful], true colour, ultra-sharp, negative space, [aspect: 1:1/4:5/16:9], negative: no text, hands, props, blur, warped label."
EXAMPLE: "Studio e-commerce photo of a matte sage ceramic mug, centred with headroom, seamless warm-white background, 45-degree hero angle, softbox upper-left, soft shadow, 85mm f/8, minimal style, true colour, ultra-sharp, negative space, 1:1, negative: no text, hands, props, blur, warped label."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
