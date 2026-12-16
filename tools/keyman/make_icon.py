"""Draw the keyboard's icon (the letter ሀ on a dark-blue tile) for the Keyman submission.

Usage: python make_icon.py   (writes ../../keyman-submission/release/a/amharic_typewriter/source/
                              amharic_typewriter.ico; needs Pillow and the Abyssinica SIL font,
                              which is under the SIL Open Font License)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "keyman-submission/release/a/amharic_typewriter/source/amharic_typewriter.ico"
FONT = Path("C:/Windows/Fonts/AbyssinicaSIL-Regular.ttf")


def tile(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=max(2, size // 6), fill=(24, 64, 128, 255))
    font = ImageFont.truetype(str(FONT), int(size * 0.8))
    d.text((size / 2, size / 2), "ሀ", font=font, fill="white", anchor="mm")
    return img


big = tile(256)
big.save(OUT, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
print("->", OUT)
