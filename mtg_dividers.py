import requests
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import os
import cairosvg

# ---- Label dimensions (taller for 2-card dividers) ----
WIDTH = 696    # 62 mm
HEIGHT = 800   # ~80 mm tall

# ---- Category symbols ----
CATEGORIES = {
    "White": "https://svgs.scryfall.io/card-symbols/W.svg",
    "Blue": "https://svgs.scryfall.io/card-symbols/U.svg",
    "Black": "https://svgs.scryfall.io/card-symbols/B.svg",
    "Red": "https://svgs.scryfall.io/card-symbols/R.svg",
    "Green": "https://svgs.scryfall.io/card-symbols/G.svg",
    "Multicolor": "https://raw.githubusercontent.com/andrewgioia/mana/master/svg/ability-domain.svg",
    "Artifact": "https://svgs.scryfall.io/card-symbols/C.svg",
    "Land": "https://raw.githubusercontent.com/andrewgioia/mana/master/svg/land.svg",
    "Tokens": "https://raw.githubusercontent.com/andrewgioia/mana/master/svg/ticket.svg"
}

# ---- Fonts ----
font_code = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", 120)
font_small = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 60)

# ---- Output folder ----
os.makedirs("labels", exist_ok=True)

# ---- Ask user for set code ----
setcode = input("Enter MTG set code (e.g. DMU, NEO, KHM): ").upper()

# ---- Fetch set data from Scryfall ----
setdata = requests.get(f"https://api.scryfall.com/sets/{setcode}").json()
name = setdata.get("name", setcode)
released = setdata.get("released_at", "")
icon_svg = setdata.get("icon_svg_uri")

print(f"\nGenerating dividers for {name} ({setcode})...")

# ---- Convert set symbol to PNG ----
png_bytes = cairosvg.svg2png(url=icon_svg, output_width=150)
set_symbol = Image.open(BytesIO(png_bytes)).convert("RGBA")

files = []

# ---- Generate labels ----
for category, icon_url in CATEGORIES.items():

    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(img)

    # ---- Convert category icon to PNG ----
    try:
        svg_data = requests.get(icon_url).content
        png = cairosvg.svg2png(bytestring=svg_data, output_width=120)
        cat_icon = Image.open(BytesIO(png)).convert("RGBA")
    except Exception:
        cat_icon = None

    # ---- First line: set symbol, category icon, set code ----
    margin = 20
    y_offset = 60

    set_x = margin
    set_y = y_offset
    img.paste(set_symbol, (set_x, set_y), set_symbol)
    x_offset = set_x + set_symbol.width + 20

    if cat_icon:
        cat_y = set_y + (set_symbol.height - cat_icon.height)//2
        img.paste(cat_icon, (x_offset, cat_y), cat_icon)
        x_offset += cat_icon.width + 20
    else:
        draw.text((x_offset, set_y), category, fill="black", font=font_code)
        x_offset += draw.textsize(category, font=font_code)[0] + 20

    draw.text((x_offset, set_y + 20), setcode, fill="black", font=font_code)

    # ---- Second line: full set name ----
    draw.text((margin, y_offset + 220), name, fill="black", font=font_small)

    # ---- Third line: release date ----
    draw.text((margin, y_offset + 320), released, fill="black", font=font_small)

    # ---- Invisible watermark to preserve canvas height ----
    draw.point((WIDTH - 1, HEIGHT - 1), fill=(0,0,0,1))  # 1-px near bottom-right

    # ---- Save file ----
    filename = f"labels/{setcode}_{category}.png"
    img.save(filename)
    files.append(filename)

print("\nGenerated labels:")
for f in files:
    print(f)

print("\nDone! Labels saved in the 'labels' folder with full height preserved.")

import subprocess

print("\nPrinting labels...")

for img in files:
    print(f"Printing: {img}")
    
    subprocess.run([
        "lp",
        "-d", "Brother_QL-700",
        "-o", "PageSize=62X1",
        "-o", "scaling=100",
        "-o", "orientation-requested=3",
        "-o", "BrCutAtEnd=ON",
        img
    ])
