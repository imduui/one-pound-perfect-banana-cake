#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
validates it, then reads it back and verifies it byte-for-byte.
Standard library only.
"""

import os
import sys

RECIPE = """One Pound Banana Cake

Flour, butter, sugar, eggs, very ripe bananas: 1 lb (454 g) each. Also 2 tsp baking powder, 1 tsp bicarbonate of soda, pinch of salt, 2 tsp vanilla.

Heat oven to 175C (350F); butter and line a 23 cm round tin. Beat butter and sugar 4 min until pale and fluffy. Beat in eggs one at a time, then vanilla. Mash bananas, fold in. Sift in flour, baking powder, bicarbonate, salt; fold until just combined.

Bake 55-65 min until deep golden and springy; a skewer comes out clean. Cool 10 min in the tin, then turn out. Moist golden crumb, caramelised banana, warm butter.

VARIATIONS: (1) Crumb top: rub 50 g each flour, sugar, cold butter to crumbs and scatter on top. (2) Chocolate marble: melt 100 g dark chocolate; swirl through half the batter.

TIPS: Moist crumb - black-skinned bananas only; underripe fruit bakes dry. Even rise - fold, never beat, once flour is in; overmixing tunnels it. Banana flavour - mash half smooth, dice the rest, so flavour fills every bite."""


def main() -> int:
    text = RECIPE.strip() + "\n"
    # Gate validation: UTF-8, 1-1000 characters, not only whitespace,
    # no control characters other than newline/tab.
    if not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"error: entry is {len(text)} chars, over the 1000 limit",
              file=sys.stderr)
        return 1
    for ch in text:
        if ord(ch) < 32 and ch not in ("\n", "\t"):
            print(f"error: control character U+{ord(ch):04X} in entry",
                  file=sys.stderr)
            return 1
    text.encode("utf-8")  # raises if not encodable

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: entry.txt does not match the recipe byte-for-byte",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
