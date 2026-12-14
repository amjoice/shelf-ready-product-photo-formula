import os

TEXT = (
    "FORMULA (swap only [PRODUCT]): Studio e-commerce photo of [PRODUCT+colour/material], "
    "centred, 70% of frame, [BACKGROUND: seamless matte-white sweep, no horizon], "
    "[ANGLE: eye-level, 30° turn], [LENS: 85mm f/8, sharp front-to-back], "
    "[LIGHTING: softbox 45° upper-left, white fill card right, contact shadow], "
    "[STYLE: premium catalogue, true colour, square crop, margins, "
    "no props/text/hands/duplicates/reflections].\n"
    "EXAMPLE: Studio e-commerce photo of matte sage 350ml ceramic mug, handle right, centred, "
    "70% of frame, seamless matte-white sweep, no horizon, eye-level 30° turn, "
    "85mm f/8 sharp front-to-back, softbox 45° upper-left, white fill card right, "
    "contact shadow, premium catalogue, true colour, square crop, margins, "
    "no props/text/hands/duplicates/reflections."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
