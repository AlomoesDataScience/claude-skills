#!/usr/bin/env python3
"""Read an order-of-battle chart picture (niehorster.org style GIF) into unit lines.

Origin: The user 2026-12-02 ("the OOB is in the symbols ... we need a method to quickly scrape it all" / "And read it all").
The site's leaf charts are single pictures: unit boxes (tactical symbols), size marks above them, the label to the right.

  python3 -I symread.py CHART.gif [CHART.gif ...] [--json OUT.json] [--k 4] [--debug]

Per box: x, y, w, h (pixels), size marks above (raw: I = bar, o = dot, X = cross), the echelon read from them,
HQ (thick top bar), the label (OCR of the strip to the right), and the parent box (traced along the chart's lines).
Fails when: boxes touch each other or a line runs through a box edge (two boxes merge or none is found); labels sit
left of or under the box (other chart styles); pixel fonts under ~7 px tall (OCR gives junk: check against the PDFs).
"""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from scipy import ndimage

ECHELON = {'o': 'squad', 'oo': 'section', 'ooo': 'platoon', 'oooo': 'column', 'I': 'company', 'II': 'battalion',
           'III': 'regiment', 'X': 'brigade', 'XX': 'division', 'XXX': 'corps', 'XXXX': 'army', 'XXXXX': 'army group'}


def load(path):
    im = Image.open(path).convert('L')
    return im, (np.asarray(im) < 128)


def runs(row):
    """Black runs in one row: list of (x0, x1) inclusive."""
    d = np.diff(np.concatenate(([0], row.astype(np.int8), [0])))
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0] - 1))


def boxes(b, wmin=20, wmax=70, hmin=12, hmax=45):
    """Axis-aligned rectangles: a top run and a bottom run with the same ends, joined by both side columns."""
    H, W = b.shape
    byrow = {}
    for y in range(H):
        for x0, x1 in runs(b[y]):
            if wmin <= x1 - x0 + 1 <= wmax: byrow.setdefault((x0, x1), []).append(y)
    found = []
    for (x0, x1), ys in byrow.items():
        ys.sort()
        for i, y1 in enumerate(ys):
            for y2 in ys[i + 1:]:
                h = y2 - y1 + 1
                if h < hmin: continue
                if h > hmax: break
                if b[y1:y2 + 1, x0].mean() > 0.95 and b[y1:y2 + 1, x1].mean() > 0.95:
                    found.append((x0, y1, x1, y2)); break
    # keep the outermost of nested or doubled frames (thick tops make several top runs)
    found.sort(key=lambda r: (r[2] - r[0]) * (r[3] - r[1]), reverse=True)
    keep = []
    for r in found:
        if any(k[0] <= r[0] and k[1] <= r[1] and k[2] >= r[2] and k[3] >= r[3] for k in keep): continue
        keep.append(r)
    return sorted(keep, key=lambda r: (r[1], r[0]))


def marks(b, r):
    """Size marks in the strip above the box: bars (I), dots (o), crosses (X), left to right."""
    x0, y1, x1, _ = r
    top = max(0, y1 - 10)
    strip = b[top:y1 - 1, x0:x1 + 1]
    if strip.size == 0: return ''
    lab, n = ndimage.label(strip, structure=np.ones((3, 3)))
    out = []
    for s in ndimage.find_objects(lab):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if w > (x1 - x0) * 0.6: continue                      # a line along the top
        if s[0].start == 0 and w <= 2: continue               # the line coming down into the box (enters from above the strip)
        if s[0].start == 0 and h <= 4: continue               # the bottom of a letter or wheel under the box above
        # k = 'I' if w <= 2 and h >= 4 else 'o' if w <= 6 and h <= 6 else 'X' if w >= 4 and h >= 4 else '?'   ... as it was (2026-12-02: small crosses read as dots)
        fill = strip[s].sum() / max(1, w * h)                 # a dot is filled (~0.8), a cross mostly empty (~0.4)
        k = 'I' if w <= 2 and h >= 4 else 'o' if fill >= 0.6 else 'X' if w >= 3 and h >= 3 else '?'
        out.append((s[1].start, k))
    return ''.join(k for _, k in sorted(out))


def interior(b, r):
    """Fingerprint of what is drawn inside the frame (the arm-of-service symbol), the same for the same symbol at
    the same box size: md5 of the packed bits, prefixed with the size."""
    import hashlib
    x0, y1, x1, y2 = r
    t = 4 if hq(b, r) else 1                                  # skip the thick HQ bar
    a = b[y1 + t:y2, x0 + 1:x1]
    return f'{a.shape[1]}x{a.shape[0]}:' + hashlib.md5(np.packbits(a).tobytes()).hexdigest()[:10]


def below(b, r):
    """Marks under the box (wheels = motorised or towed, letters such as B): count of dot-like and other shapes."""
    x0, _, x1, y2 = r
    strip = b[y2 + 1:min(b.shape[0], y2 + 10), x0 - 3:x1 + 4]
    if strip.size == 0: return ''
    lab, n = ndimage.label(strip, structure=np.ones((3, 3)))
    out = []
    for s in ndimage.find_objects(lab):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if w <= 2 and h >= strip.shape[0] - 1: continue      # a line going on down
        out.append((s[1].start, 'o' if w <= 6 and h <= 6 else 'L' if w <= 8 else '='))
    return ''.join(k for _, k in sorted(out))


def hq(b, r):
    x0, y1, x1, _ = r
    return bool(b[y1:y1 + 3, x0:x1 + 1].mean() > 0.9)


def ocr(img, k):
    x = img.resize((img.width * k, img.height * k), Image.LANCZOS).filter(ImageFilter.GaussianBlur(k / 3))
    x = ImageOps.expand(x, 40, 255)
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f: x.save(f.name)
    try: t = subprocess.run(['tesseract', f.name, '-', '--psm', '6', '--dpi', '300'], capture_output=True, text=True).stdout
    finally: os.remove(f.name)
    t = ' / '.join(l.strip() for l in t.splitlines() if l.strip())
    return fix(t)


def fix(t):
    """Pixel-font OCR slips: $ and S for 8 next to digits, ii for ü, O.T. read as Ot./OF."""
    import re
    t = re.sub(r'\$(?=\d)|(?<=\d)\$', '8', t)
    t = t.replace('fiihr', 'führ').replace('Fiihr', 'Führ').replace('Sii', 'Sü').replace('iib', 'üb')
    t = re.sub(r'\b(?:Ot|OF|OT)\.', 'O.T.', t)
    return t


def label(im, b, r, rs, k, width=150):
    """The strip right of the box, stopped short of the next box or line to the right."""
    x0, y1, x1, y2 = r
    lx0, ly0, ly1 = x1 + 2, max(0, y1 - 14), min(b.shape[0], y2 + 16)
    lx1 = min(b.shape[1], lx0 + width)
    for o in rs:
        if o is not r and o[0] > x1 and o[1] < ly1 and o[3] > ly0: lx1 = min(lx1, o[0] - 14)
    if lx1 - lx0 < 8: return ''
    return ocr(im.crop((lx0, ly0, lx1, ly1)), k)


def under(im, b, r, rs, k):
    """The strip under a top box (commander, chief of staff on Soviet charts), stopped at the next box below."""
    x0, y1, x1, y2 = r
    ly0, ly1 = y2 + 9, min(b.shape[0], y2 + 40)
    for o in rs:
        if o is not r and o[1] > y2 and o[0] < x1 + 120 and o[2] > x0 - 40: ly1 = min(ly1, o[1] - 12)
    if ly1 - ly0 < 6: return ''
    return ocr(im.crop((max(0, x0 - 40), ly0, min(b.shape[1], x1 + 120), ly1)), k)


def parents(b, rs):
    """Trace the chart lines: the box whose own line (leaving its bottom or left) reaches this box's top or left side.
    Lines = black pixels outside every box and its mark and label strip; each line component lists the boxes it touches;
    the touching box highest up (then leftmost) is the parent of the others."""
    m = b.copy()
    for x0, y1, x1, y2 in rs: m[max(0, y1 - 12):y2 + 1, x0:x1 + 1] = False   # box and marks
    lab, n = ndimage.label(m, structure=np.ones((3, 3)))
    par = [None] * len(rs)
    comp_boxes = {}
    for i, (x0, y1, x1, y2) in enumerate(rs):
        ring = lab[max(0, y1 - 13):min(lab.shape[0], y2 + 3), max(0, x0 - 2):min(lab.shape[1], x1 + 3)]
        for c in set(np.unique(ring)) - {0}: comp_boxes.setdefault(c, set()).add(i)
    for c, ids in comp_boxes.items():
        if len(ids) < 2: continue
        sl = ndimage.find_objects(lab == c)[0]
        if (sl[0].stop - sl[0].start) < 3 and (sl[1].stop - sl[1].start) < 3: continue   # text speck
        top = min(ids, key=lambda i: (rs[i][1], rs[i][0]))
        for i in ids:
            if i != top and (par[i] is None or rs[par[i]][1] > rs[top][1]): par[i] = top
    return par


def read(path, k=4, debug=False):
    im, b = load(path)
    rs = boxes(b)
    par = parents(b, rs)
    out = []
    for i, r in enumerate(rs):
        mk = marks(b, r)
        out.append({'i': i, 'x': int(r[0]), 'y': int(r[1]), 'w': int(r[2] - r[0] + 1), 'h': int(r[3] - r[1] + 1),
                    'marks': mk, 'echelon': ECHELON.get(mk, ''), 'hq': hq(b, r), 'sym': interior(b, r), 'below': below(b, r),
                    'label': label(im, b, r, rs, k), 'under': under(im, b, r, rs, k) if par[i] is None else '',
                    'parent': par[i]})
    return out


def main(a):
    js = a[a.index('--json') + 1] if '--json' in a else None
    k = int(a[a.index('--k') + 1]) if '--k' in a else 4
    files = [x for j, x in enumerate(a) if not x.startswith('--') and (j == 0 or a[j - 1] not in ('--json', '--k'))]
    allout = {}
    for f in files:
        units = read(f, k); allout[f] = units
        print(f'== {f}: {len(units)} boxes')
        for u in units:
            print(f"  {u['i']:>3} p{'' if u['parent'] is None else u['parent']:<3} {u['echelon'] or u['marks'] or '-':<10}"
                  f" {'HQ ' if u['hq'] else '   '}{u['sym'][-6:]} {u['below']:<4} {u['label'][:60]}" + (f"  [under: {u['under'][:60]}]" if u['under'] else ''))
    if js: json.dump(allout, open(js, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(sys.argv[1:])
