#!/usr/bin/env python3
"""listnames.py FILE.wiki [--sections REGEX] [--max N]
Print the linked article names under each section heading of a Wikipedia list article (dump text).
The user 2026-12-02: "look at the big articles containing all the ww2 equipment ... they give you all the names".
--sections: only headings matching REGEX (case-insensitive). Names are de-duplicated per section, in order."""
import re, sys
a = sys.argv[1:]
if not a: print(__doc__); sys.exit(1)
f = a[0]; sec = None; mx = 400
if '--sections' in a: sec = re.compile(a[a.index('--sections') + 1], re.I)
if '--max' in a: mx = int(a[a.index('--max') + 1])
t = open(f, encoding='utf-8').read()
t = re.sub(r'<ref[^>]*/>', '', t); t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
path = []; names = {}; order = []
for line in t.split('\n'):
    m = re.match(r'^(=+)\s*(.*?)\s*\1\s*$', line)
    if m:
        lv = len(m.group(1)); path = path[:max(0, lv - 2)] + [m.group(2)]; continue
    key = ' > '.join(path)
    for l in re.findall(r'\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]', line):
        l = l.strip()
        if l.startswith(('File:', 'Image:', 'Category:')) or re.match(r'^\d{3,4}$', l): continue
        if key not in names: names[key] = []; order.append(key)
        if l not in names[key]: names[key].append(l)
n = 0
for k in order:
    if sec and not sec.search(k): continue
    print(f'## {k} ({len(names[k])})'); print('  ' + ' | '.join(names[k])); n += 1
    if n >= mx: break
