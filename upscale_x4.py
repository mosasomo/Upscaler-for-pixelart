"""Drag and drop image(s) onto this file (or upscale_x4.bat) to save a sharp 400% copy.

Uses nearest-neighbor scaling, so pixel art stays crisp. The copy is saved next
to the original as <name>_x4.png. The original is never changed.
"""
import sys
from pathlib import Path

from PIL import Image

SCALE = 4


def main():
    files = sys.argv[1:]
    failed = False
    if not files:
        print("Drag one or more images onto this file to upscale them.")
        failed = True
    for f in files:
        src = Path(f)
        try:
            with Image.open(src) as im:
                big = im.resize((im.width * SCALE, im.height * SCALE), Image.NEAREST)
                out = src.with_name(f"{src.stem}_x{SCALE}.png")
                big.save(out)
            print(f"Saved {out}  ({big.width}x{big.height})")
        except Exception as e:
            print(f"Failed on {src}: {e}")
            failed = True
    # Close automatically on success; stay open only if something went wrong.
    if failed:
        input("\nPress Enter to close...")


if __name__ == "__main__":
    main()
