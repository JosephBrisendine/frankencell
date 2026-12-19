# Makes the web image, social card and favicon for frankencell.com from the 16 Dec cartoon.
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
im.save(f"{out}/frankencell-it-grows.webp", "WEBP", quality=88, method=6)
im.resize((1200, 675), Image.LANCZOS).save(f"{out}/social-card.png", optimize=True)
cx, cy, s = 1272, 714, 880
blob = im.crop((cx - s//2, cy - s//2, cx + s//2, cy + s//2))
blob.resize((256, 256), Image.LANCZOS).save(f"{out}/favicon.png", optimize=True)
blob.resize((180, 180), Image.LANCZOS).save(f"{out}/apple-touch-icon.png", optimize=True)
