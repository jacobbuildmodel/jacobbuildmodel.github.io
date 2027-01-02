#!/usr/bin/env python3
"""python -I -B tools/pictures/make_pictures.py <site root>

Draws each project's picture (scenes.py, parts.py) from the numbers in its article and writes, for each page:
  assets/covers/<page>.svg   360 x 200, inlined by layouts/partials/cover.html and work_card.html. The movement is in
                             assets/css/extended/pictures.css, so the file itself holds no style block.
  assets/covers/<page>.png   1200 x 630 share-card base: the finished picture on the right, the left clear for the title
and data/covers.yaml, the source and dates printed under the picture. Needs Playwright and Pillow for the PNG files.
"""
import io, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from scenes import SCENES, CREDIT
from parts import wrap


def main():
    root = pathlib.Path(sys.argv[1]); out = root / 'assets' / 'covers'
    from PIL import Image
    from playwright.sync_api import sync_playwright
    rows = ["# What each project's picture was drawn from. WRITTEN BY tools/pictures/make_pictures.py; do not edit by hand.\n"]
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 360, 'height': 200}, device_scale_factor=600/360, reduced_motion='reduce')
        for page, (draw, say, alt) in SCENES.items():
            full = wrap(draw(), alt)
            site = re.sub(r'<style>.*?</style>', '', full, flags=re.S).replace('<svg ', "<svg class='pic' ", 1)
            site = re.sub(r"class='(up|drop|move|wipe|drive|bob)'", r"class='pic-\1'", site)
            (out / f'{page}.svg').write_text(site, encoding='utf-8', newline='\n')
            g.set_content(f"<body style='margin:0'>{full}</body>"); g.wait_for_timeout(120)
            im = Image.open(io.BytesIO(g.screenshot())).convert('RGB')
            card = Image.new('RGB', (1200, 630), '#ffffff'); card.paste(im, (1200 - im.width, (630 - im.height)//2))
            card.save(out / f'{page}.png', optimize=True)
            src, dates = CREDIT[page]
            rows.append(f'"{page}":\n  source: {json.dumps(src)}\n  dates: {json.dumps(dates)}\n')
        b.close()
    (root / 'data' / 'covers.yaml').write_text(''.join(rows), encoding='utf-8', newline='\n')
    print(len(SCENES), 'pictures')


if __name__ == "__main__":
    main()
