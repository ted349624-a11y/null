# Regenerate the icon set: python3 scripts/make-icons.py (needs Pillow).
# Null Family icon set: the white dragon (frontend/icons/null-dragon.png, transparent) on a black square.
from PIL import Image
import os, base64, io

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frontend")
SRC = f"{OUT}/icons/null-dragon.png"
BG = (5, 5, 5, 255)
dragon = Image.open(SRC).convert("RGBA")


def icon(size, pad=0.10, rounded=False):
    """Dragon centred on black; pad = empty margin on each side as a share of the icon."""
    S = 4
    n = size * S
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    if rounded:
        from PIL import ImageDraw
        ImageDraw.Draw(im).rounded_rectangle([0, 0, n - 1, n - 1], radius=round(n * 0.22), fill=BG)
    else:
        im.paste(BG, [0, 0, n, n])
    box = n * (1 - 2 * pad)
    k = box / max(dragon.size)  # scale up or down to fill the box
    d = dragon.resize((round(dragon.width * k), round(dragon.height * k)), Image.LANCZOS)
    im.alpha_composite(d, ((n - d.width) // 2, (n - d.height) // 2))
    return im.resize((size, size), Image.LANCZOS)


# tab icons: small sizes need the dragon as big as possible
icon(16, pad=0.02).save(f"{OUT}/icons/favicon-16.png")
icon(32, pad=0.04).save(f"{OUT}/icons/favicon-32.png")
icon(48, pad=0.04).save(f"{OUT}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

# SVG favicon: rounded black tile with the dragon embedded as a PNG
buf = io.BytesIO(); icon(128, pad=0.08, rounded=True).save(buf, "PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
with open(f"{OUT}/icons/favicon.svg", "w") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><image width="128" height="128" href="data:image/png;base64,{b64}"/></svg>\n')

# app / home-screen icons
icon(192, pad=0.10).save(f"{OUT}/icons/icon-192.png", optimize=True)
icon(512, pad=0.10).save(f"{OUT}/icons/icon-512.png", optimize=True)
icon(512, pad=0.20).save(f"{OUT}/icons/icon-maskable-512.png", optimize=True)  # safe zone for masks
for name in ("apple-touch-icon.png", "apple-touch-icon-precomposed.png"):
    icon(180, pad=0.10).convert("RGB").save(f"{OUT}/{name}", optimize=True)

print("icons written")
