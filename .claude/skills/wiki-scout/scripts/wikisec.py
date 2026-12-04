"""wikisec.py FILE.wiki... [--sections REGEX] [--skip REGEX] [--per N] [--lead N] [--cap N] [--out FILE]

Cliff-note extract from saved .wiki articles (dumpget output): the lead (first N chars) plus the sections whose
heading matches REGEX, markup stripped (templates, refs, tables, files, comments; links -> their text), each
article capped at --cap chars. For reading many articles cheaply instead of whole files.
--skip drops headings matching it (early life, awards...); --per caps each section. Defaults: --lead 600 --cap 1500
--per 600, sections = none (lead only). Prints to stdout or --out.
Fails when: an article keeps its war years under a heading the regex misses (check the heading list printed
after each title), or the infobox holds the only dates (it is dropped; use ww2/scripts/infobox.py).
"""
import re
import sys


def strip_templates(t):
    out, depth, i = [], 0, 0
    while i < len(t):
        if t.startswith("{{", i):
            depth += 1; i += 2; continue
        if depth and t.startswith("}}", i):
            depth -= 1; i += 2; continue
        if not depth:
            out.append(t[i])
        i += 1
    return "".join(out)


def clean(t):
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<ref[^>]*/>", "", t)
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = strip_templates(t)
    t = re.sub(r"\{\|.*?\|\}", "", t, flags=re.S)  # tables
    t = re.sub(r"\[\[(?:File|Image|Category):[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]", "", t)
    t = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", t)
    t = re.sub(r"'{2,}", "", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()


def split(text):
    parts = re.split(r"^(={2,4})\s*(.*?)\s*\1\s*$", text, flags=re.M)
    lead, secs = parts[0], []
    for k in range(1, len(parts) - 2, 3):
        secs.append((parts[k + 1], parts[k + 2]))
    return lead, secs


def main(a):
    def opt(name, default):
        if name in a:
            i = a.index(name); v = a[i + 1]; del a[i:i + 2]; return v
        return default
    rx = opt("--sections", None); lead_n = int(opt("--lead", 600)); cap = int(opt("--cap", 1500)); skip = opt("--skip", None); per = int(opt("--per", 600))
    out = opt("--out", None)
    res = []
    for f in a:
        lead, secs = split(open(f, encoding="utf-8", errors="replace").read())
        name = f.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        body = clean(lead)[:lead_n]
        heads = [h for h, _ in secs]
        if rx:
            for h, s in secs:
                if re.search(rx, h, re.I) and not (skip and re.search(skip, h, re.I)) and len(body) < cap:
                    body += f"\n[{h}] " + clean(s)[:per]
        res.append(f"### {name}\n(sections: {' | '.join(heads)[:300]})\n{body[:cap]}\n")
    txt = "\n".join(res)
    if out:
        open(out, "w", encoding="utf-8").write(txt); print(f"{len(res)} articles, {len(txt)} chars -> {out}")
    else:
        print(txt)


if __name__ == "__main__":
    main(sys.argv[1:])
