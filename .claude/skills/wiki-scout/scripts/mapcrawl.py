#!/usr/bin/env python3
"""mapcrawl.py START_URL OUTDIR [--prefix URLPREFIX ...] [--pause 4] [--max 3000]
Crawl a site of image-map pages (org charts as pictures with clickable symbols, e.g. niehorster.org's OOBs).
The user 2026-12-02: "the OOB is in the symbols, which are linkable, we need a method to quickly scrape it all" /
"they have tool tips too": the tooltips are the <area title=/alt=> attributes, read from the HTML (no browser).
- Follows <area href> and <a href> links whose absolute URL starts with a --prefix (default: START's folder).
- One request at a time, --pause seconds between (polite; check site-rules first). Resumable: pages already in
  OUTDIR/pages are read from disk, not fetched again.
- Writes OUTDIR/pages/<path>.html (raw, untrusted, never executed), OUTDIR/tree.tsv (depth, page, link, area title,
  alt, kind) and OUTDIR/text/<path>.txt (the page's visible text, for pages with tables or notes),
  OUTDIR/images.tsv (each page's chart image URL), OUTDIR/outside.tsv (links outside the prefixes, not followed)."""
import html, os, re, sys, time, urllib.parse, urllib.request
a = sys.argv[1:]
if len(a) < 2: print(__doc__); sys.exit(1)
start, out = a[0], a[1]; pre = []; pause = 4.0; mx = 3000
i = 2
while i < len(a):
    if a[i] == '--prefix': pre.append(a[i + 1]); i += 2
    elif a[i] == '--pause': pause = float(a[i + 1]); i += 2
    elif a[i] == '--max': mx = int(a[i + 1]); i += 2
    else: print('unknown', a[i]); sys.exit(1)
if not pre: pre = [start.rsplit('/', 1)[0] + '/']
UA = 'mapcrawl/1.0 (research script; one request at a time)'
os.makedirs(os.path.join(out, 'pages'), exist_ok=True); os.makedirs(os.path.join(out, 'text'), exist_ok=True)
host = urllib.parse.urlparse(start).netloc
def local(u, d, ext):
    p = urllib.parse.urlparse(u).path.lstrip('/'); p = re.sub(r'[^A-Za-z0-9._/-]', '_', p)
    if not p.endswith(ext): p += ext
    return os.path.join(out, d, p)
fetched = 0
def get(u):
    global fetched
    f = local(u, 'pages', '.html')
    if os.path.exists(f): return open(f, encoding='utf-8', errors='replace').read()
    if fetched: time.sleep(pause)
    fetched += 1
    req = urllib.request.Request(u, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            b = r.read(); t = b.decode(r.headers.get_content_charset() or 'latin-1', errors='replace')
    except Exception as e:
        print('ERR', u, e, flush=True); return None
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(t)
    return t
def attrs(tag):
    return {k.lower(): html.unescape(v or w) for k, v, w in re.findall(r'(\w+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', tag)}
def vis(t):
    t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t); t = re.sub(r'(?i)<br\s*/?>|</(p|tr|div|h\d|li|table)>', '\n', t)
    t = re.sub(r'(?i)</t[dh]>', '\t', t); t = re.sub(r'<[^>]+>', '', t); t = html.unescape(t)
    return '\n'.join(l.strip() for l in t.split('\n') if l.strip())
tree = open(os.path.join(out, 'tree.tsv'), 'w', encoding='utf-8'); tree.write('depth\tpage\tlink\ttitle\talt\tkind\n')
imgs = open(os.path.join(out, 'images.tsv'), 'w', encoding='utf-8'); outside = {}
SKIPIMG = re.compile(r'(?i)010_pix|button|spacer|\.ico$')   # site furniture (niehorster: 010_pix/buttons_small)
seen = {start}; queue = [(start, 0)]; n = 0
while queue and n < mx:
    u, dep = queue.pop(0); t = get(u); n += 1
    if t is None: continue
    tx = vis(t); tf = local(u, 'text', '.txt'); os.makedirs(os.path.dirname(tf), exist_ok=True); open(tf, 'w', encoding='utf-8').write(tx)
    # for m in re.finditer(r'(?i)<img\b[^>]*usemap[^>]*>', t):   ... as it was (2026-12-02: leaf charts have no map, so they were missed)
    #     imgs.write(u + '\t' + urllib.parse.urljoin(u, attrs(m.group(0)).get('src', '')) + '\n')
    for m in re.finditer(r'(?i)<img\b[^>]*>', t):   # every picture but the site's buttons; column 3 says whether it carries links
        a = attrs(m.group(0)); src = a.get('src', '')
        if not src or SKIPIMG.search(src): continue
        imgs.write(u + '\t' + urllib.parse.urljoin(u, src) + '\t' + ('map' if 'usemap' in a else 'leaf') + '\n')
    for m in re.finditer(r'(?i)<(area|a)\b[^>]*>', t):
        kind = m.group(1).lower(); at = attrs(m.group(0)); h = at.get('href', '')
        if not h or h.startswith(('javascript:', 'mailto:', '#')): continue
        v = urllib.parse.urljoin(u, h).split('#')[0]
        tree.write(f"{dep}\t{u}\t{v}\t{at.get('title', '')}\t{at.get('alt', '')}\t{kind}\n")
        if urllib.parse.urlparse(v).netloc != host or not any(v.startswith(p) for p in pre):
            outside[v] = outside.get(v, 0) + 1; continue
        if not re.search(r'\.html?$', v, re.I): continue
        if v not in seen: seen.add(v); queue.append((v, dep + 1))
    if n % 25 == 0: print(f'{n} pages, {len(queue)} queued, {fetched} fetched', flush=True)
tree.close(); imgs.close()
with open(os.path.join(out, 'outside.tsv'), 'w', encoding='utf-8') as o:
    for v, c in sorted(outside.items(), key=lambda x: -x[1]): o.write(f'{c}\t{v}\n')
print(f'done: {n} pages read, {fetched} fetched, {len(queue)} left in queue, {len(outside)} outside links', flush=True)
