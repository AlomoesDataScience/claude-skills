#!/usr/bin/env python3
"""infobox.py DIR|FILE... [--fields a,b,c] [--tsv OUT]
Read the weapon infobox of each Wikipedia dump article (.wiki) and print one compact line per item:
service, production, number made, calibre/cartridge, action, rate, velocity, range, feed, weight, filling.
Refs, templates and links are cleaned to plain text. --tsv writes all fields to a file too."""
import os, re, sys
a = sys.argv[1:]
if not a: print(__doc__); sys.exit(1)
F = ['service', 'production_date', 'number', 'cartridge', 'caliber', 'action', 'rate', 'velocity', 'range', 'max_range',
     'feed', 'weight', 'filling', 'filling_weight', 'detonation', 'armour', 'penetration']
out = None
if '--fields' in a: i = a.index('--fields'); F = a[i + 1].split(','); del a[i:i + 2]
if '--tsv' in a: i = a.index('--tsv'); out = a[i + 1]; del a[i:i + 2]
files = []
for p in a:
    if os.path.isdir(p): files += sorted(os.path.join(p, x) for x in os.listdir(p) if x.endswith('.wiki'))
    else: files.append(p)
def clean(v):
    v = re.sub(r'<ref[^>]*/>', '', v); v = re.sub(r'<ref[^>]*>.*?</ref>', '', v, flags=re.S); v = re.sub(r'<!--.*?-->', '', v, flags=re.S)
    v = re.sub(r'\{\{(?:convert|cvt)\|([^|}]+)\|([^|}]+)(?:\|[^|}]+)?\|([^|}]+)[^}]*\}\}', r'\1-\2 \3', v) if re.search(r'\{\{(?:convert|cvt)\|[^|}]+\|(?:to|-|–)\|', v) else v
    v = re.sub(r'\{\{(?:convert|cvt)\|([^|}]+)\|([^|}]+)[^}]*\}\}', r'\1 \2', v)
    v = re.sub(r'\{\{(?:circa|c\.)\|([^|}]+)\}\}', r'c. \1', v, flags=re.I)
    v = re.sub(r'\{\{(?:ubl|plainlist|unbulleted list|hlist)\|', '', v, flags=re.I)
    v = re.sub(r'\{\{[^{}]*\}\}', '', v); v = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', v)
    v = re.sub(r'<br\s*/?>', '; ', v); v = re.sub(r'<[^>]+>', '', v); v = re.sub(r"'{2,}", '', v)
    return re.sub(r'\s+', ' ', v).strip(' ;*|}')
rows = []
for f in files:
    t = open(f, encoding='utf-8').read()
    m = re.search(r'\{\{\s*Infobox[^\n]*\n(.*?)\n\}\}', t, re.S)
    box = m.group(1) if m else ''
    d = {}
    for line in re.split(r'\n\s*\|', '\n' + box):
        if '=' not in line: continue
        k, v = line.split('=', 1); k = k.strip().lower(); v = clean(v)
        if v and k not in d: d[k] = v
    rows.append((os.path.basename(f)[:-5], d))
for n, d in rows:
    bits = [f'{k}={d[k][:70]}' for k in F if k in d]
    print(f'- {n}: ' + ('; '.join(bits) if bits else '(no infobox)'))
if out:
    with open(out, 'w', encoding='utf-8') as o:
        o.write('item\t' + '\t'.join(F) + '\n')
        for n, d in rows: o.write(n + '\t' + '\t'.join(d.get(k, '').replace('\t', ' ') for k in F) + '\n')
