#!/usr/bin/env python3
"""symkey.py PDF PAGES OUTDIR [--dpi 300] [--prefix NH]
Build a symbol dictionary from a symbol-key page laid out as a grid of cells (symbol drawn above its caption),
e.g. Niehorster's "German Organizational Symbols 1943" (vol. 5/I book pp. 6-7 = PDF pages 10-11).
The user 2026-12-02: "Can you import the symbols as characters for a text look up for your OCR?"
- Renders each page (pdftoppm, DPI), finds the table grid lines (OpenCV morphology), cuts each cell.
- Caption = the PDF's own words (pdftotext -bbox) in the lower part of the cell; symbol = the ink above it, cropped.
  When the captions are outlines, not text (Niehorster's key pages: 6 words a page), the caption is the cell's bottom
  block of ink (below a blank gap of GAP px, default 12 at 300 dpi) read with Tesseract, and the headings come from one
  Tesseract pass over the page (capitalised lines outside the cells).
- Section = the nearest capitalised heading line above the table (e.g. WEAPONS, INFANTRY INSPECTORATE UNITS).
- Writes OUTDIR/png/<code>.png (black on white, cropped) and OUTDIR/symbols.json: code, name, section, page, size.
Codes are short text keys ("NH.weapons.machine-gun"); the same key is what symread.py prints when it finds the symbol.
PAGES: "10-11" or "10,11"."""
import json, os, re, subprocess, sys, tempfile
import cv2, numpy as np
def ocr(im, psm=6):
    f = tempfile.mktemp(suffix='.png'); cv2.imwrite(f, im)
    r = subprocess.run(['tesseract', f, '-', '--psm', str(psm)], capture_output=True, text=True).stdout; os.remove(f)
    return re.sub(r'\s+', ' ', r).strip()
def ocr_lines(im):
    f = tempfile.mktemp(suffix='.png'); cv2.imwrite(f, im)
    r = subprocess.run(['tesseract', f, '-', '--psm', '3', 'tsv'], capture_output=True, text=True).stdout; os.remove(f)
    lines = {}
    for row in r.split('\n')[1:]:
        c = row.split('\t')
        if len(c) < 12 or not c[11].strip() or float(c[10]) < 40: continue
        k = (c[2], c[3], c[4]); lines.setdefault(k, []).append((int(c[6]), int(c[7]), c[11]))
    return [(min(w[1] for w in v), ' '.join(w[2] for w in sorted(v))) for v in lines.values()]
a = sys.argv[1:]
if len(a) < 3: print(__doc__); sys.exit(1)
pdf, pages, out = a[0], a[1], a[2]; dpi = 300; pre = 'NH'; GAP = 12
if '--gap' in a: GAP = int(a[a.index('--gap') + 1])
if '--dpi' in a: dpi = int(a[a.index('--dpi') + 1])
if '--prefix' in a: pre = a[a.index('--prefix') + 1]
pl = []
for part in pages.split(','):
    if '-' in part: x, y = part.split('-'); pl += list(range(int(x), int(y) + 1))
    else: pl.append(int(part))
os.makedirs(os.path.join(out, 'png'), exist_ok=True)
sc = dpi / 72.0
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:40] or 'x'
syms = []; used = {}
for pg in pl:
    tmp = tempfile.mkdtemp()
    subprocess.run(['pdftoppm', '-r', str(dpi), '-gray', '-png', '-f', str(pg), '-l', str(pg), pdf, os.path.join(tmp, 'p')], check=True)
    img = cv2.imread(os.path.join(tmp, sorted(os.listdir(tmp))[0]), cv2.IMREAD_GRAYSCALE)
    html = subprocess.run(['pdftotext', '-bbox', '-f', str(pg), '-l', str(pg), pdf, '-'], capture_output=True, text=True).stdout
    words = [(float(x0) * sc, float(y0) * sc, float(x1) * sc, float(y1) * sc, w) for x0, y0, x1, y1, w in
             re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', html)]
    bw = (img < 160).astype(np.uint8) * 255
    H, W = bw.shape
    hl = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (W // 12, 1)))
    vl = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, H // 40)))
    grid = cv2.bitwise_or(hl, vl)
    cells = cv2.bitwise_not(grid)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cells, 4)
    boxes = []
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if w < W * 0.03 or h < H * 0.02 or w > W * 0.5 or h > H * 0.2: continue
        boxes.append((x, y, w, h))
    # headings: lines of capitals outside every cell
    def inside(wx, wy): return any(x <= wx <= x + w and y <= wy <= y + h for x, y, w, h in boxes)
    heads = {}
    for x0, y0, x1, y1, w in words:
        if inside((x0 + x1) / 2, (y0 + y1) / 2): continue
        if re.fullmatch(r"[A-Z,&'/-]{2,}", w): heads.setdefault(round(y0 / 20), []).append((x0, y0, w))
    hl2 = sorted((min(v[1] for v in vs), ' '.join(v[2] for v in sorted(vs))) for vs in heads.values())
    # if not hl2:   ... as it was (2026-12-02: the page title is real text, so the outlined subheadings were never read)
    if True:   # outlined text: headings by OCR (capitalised lines whose middle is outside every cell), merged with the text ones
        for yy, t in ocr_lines(255 - bw):
            if re.fullmatch(r"[A-Z ,&'/-]{6,}", t) and not inside(W / 2, yy + 5) and all(t != h for _, h in hl2): hl2.append((yy, t))
        hl2.sort()
    for x, y, w, h in sorted(boxes, key=lambda b: (b[1] // 20, b[0])):
        cw = [t for t in words if x <= (t[0] + t[2]) / 2 <= x + w and y <= (t[1] + t[3]) / 2 <= y + h]
        cap = [t for t in cw if t[1] > y + 0.5 * h]
        pad = 4
        if cap:
            ctop = min(t[1] for t in cap)
            lines = {}
            for t in sorted(cap, key=lambda t: (round(t[1] / (6 * sc)), t[0])): lines.setdefault(round(t[1] / (6 * sc)), []).append(t[4])
            name = ' '.join(' '.join(v) for _, v in sorted(lines.items())).replace('- ', '-')
        else:   # outlined captions: the bottom ink block below a blank gap of GAP px, read by OCR
            cell = bw[y + pad:y + h - pad, x + pad:x + w - pad]
            rows = np.nonzero(cell.sum(axis=1))[0]
            if len(rows) == 0: continue
            r = rows[-1]; blank = 0; top = r
            while r > 0:
                r -= 1
                if cell[r].any(): blank = 0; top = r
                else:
                    blank += 1
                    if blank >= GAP: break
            if r <= 0: continue   # one block only: a text cell, no symbol
            capim = cell[top:rows[-1] + 1]
            name = ocr(cv2.copyMakeBorder(255 - capim, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255))
            name = name.replace('- ', '-').strip(' |.')
            if not name: continue
            ctop = y + pad + top
        sub = bw[y + pad:int(ctop) - 2, x + pad:x + w - pad]
        ys, xs = np.nonzero(sub)
        if len(xs) < 20: continue
        crop = sub[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        sec = next((t for yy, t in reversed(hl2) if yy < y), '')
        code = f"{pre}.{slug(sec)}.{slug(name)}"
        if code in used: used[code] += 1; code += f"-{used[code]}"
        else: used[code] = 1
        cv2.imwrite(os.path.join(out, 'png', code + '.png'), 255 - crop)
        syms.append({'code': code, 'name': name, 'section': sec, 'page': pg, 'w': int(crop.shape[1]), 'h': int(crop.shape[0])})
json.dump({'dpi': dpi, 'source': pdf, 'symbols': syms}, open(os.path.join(out, 'symbols.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(f'{len(syms)} symbols ->', out)
from collections import Counter
for s, c in Counter(s['section'] for s in syms).items(): print(f'  {c:3d}  {s}')
