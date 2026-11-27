# Upscaler for pixelart

Drag and drop pixel art onto a script to get a sharp 400% copy, with no blur.

Most apps enlarge images with smooth scaling, which blends neighbouring pixels and makes pixel art blurry. This script uses **nearest neighbor** scaling instead, so every pixel becomes a crisp square block.

![Comparison: nearest neighbor vs smooth upscaling](upscale_comparison.png)

## Requirements

- Windows
- [Python 3](https://www.python.org/downloads/)
- Pillow: `pip install pillow`

## Usage

1. Keep `upscale_x4.bat` and `upscale_x4.py` in the same folder.
2. Drag one or more images onto `upscale_x4.bat`.
3. A copy named `<name>_x4.png` is saved next to each original. The original is not changed.

The window closes automatically when it's done. It stays open only if something goes wrong, so you can read the error.

You can also run it from a terminal:

```
python upscale_x4.py image.png
```

## Changing the scale

Open `upscale_x4.py` and change `SCALE = 4` to another whole number (for example `8` for 800%). Whole numbers keep every pixel the same size.

## Tip

For the cleanest result, draw with anti-aliasing turned off so every pixel is a solid colour.
