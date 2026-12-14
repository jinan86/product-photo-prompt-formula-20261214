#!/usr/bin/env python3
"""Write the make.fun entry text to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os

ENTRY = (
    "Formula: Photorealistic studio product photo of [product] in "
    "[material/color], lighting: [soft window light from left], "
    "background: [matte beige seamless backdrop], camera angle: "
    "[45-degree hero view, slightly above], lens: [85mm at f/2.8, "
    "shallow depth], style: [minimal editorial, crisp texture, "
    "true color, no text or hands].\n"
    "Example: Photorealistic studio product photo of a ceramic "
    "mug in speckled matte sage glaze, filled with black coffee, "
    "lighting: soft window light from left, background: matte beige "
    "seamless backdrop, camera angle: 45-degree hero view, slightly "
    "above, lens: 85mm at f/2.8, shallow depth, style: minimal "
    "editorial, crisp texture, true color, gentle shadow, faint steam."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry must be 1-780 characters, got {len(text)}")
    words = len(text.split())
    if words >= 120:
        raise ValueError(f"entry must be under 120 words, got {words}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
