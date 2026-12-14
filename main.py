"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA (swap only [PRODUCT]): Photorealistic studio e-commerce photo; "
    "SUBJECT=[product, material, color, key detail], front/label to camera; "
    "FRAME=single centered hero, 70% of vertical 4:5, crop-safe headroom; "
    "ANGLE=eye-level 45° three-quarter; LENS=85mm f/8, tack-sharp; "
    "BACKGROUND=seamless warm-white, invisible horizon; "
    "SURFACE=matte pale stone; "
    "LIGHT=softbox upper-left, weak fill right, rim behind, soft grounded shadow; "
    "COLOR=5500K true-to-life, even exposure; "
    "STYLE=premium minimal, crisp texture; "
    "AVOID=hands, props, text/logos, glare, distortion, clutter.\n"
    "EXAMPLE: Matte sage ceramic mug, speckled glaze, handle right, "
    "centered in 4:5, eye-level 45°, 85mm f/8, warm-white backdrop, "
    "pale stone, softbox upper-left, fill/rim, true color, no props/text."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
