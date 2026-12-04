#!/usr/bin/env python3
"""cspeek (called by peek for .cs files and folders) - read C# by method, not by line range, without the comments.
  peek FILE.cs                     outline: every type and method with its lines and size
  peek FILE.cs|FOLDER NAME ...     the named members (Method, Type.Method; several at once; a folder finds the file)
  options: --comments keep comments   --fields the fields too (outline)   --max N lines in all (default 220)
Line numbers are the file's own; a jump in them is a dropped comment; '//…' marks a dropped trailing comment.
The user 2026-12-01: "ideally we have a way to make that cheaper" (file reads; 36 % of Sim/Tactical is comments)."""
import os, re, sys

def mask(s):
    """same length, strings and comments blanked (newlines kept); returns (masked, comment spans)"""
    o = list(s); n = len(s); coms = []
    def blank(a, b):
        for k in range(a, min(b, n)):
            if o[k] != "\n": o[k] = " "
    def string(i):                       # i at the first prefix char or quote; returns the index after the string
        j = i; pre = ""
        while s[j] in "$@": pre += s[j]; j += 1
        q = 0
        while j + q < n and s[j + q] == '"': q += 1
        if q >= 3:                       # raw string
            e = s.find('"' * q, j + q); e = n if e < 0 else e + q
            while e < n and s[e] == '"': e += 1
            return e
        j += 1
        while j < n:
            c = s[j]
            if c == '"':
                if "@" in pre and s[j + 1:j + 2] == '"': j += 2; continue
                return j + 1
            if c == "\\" and "@" not in pre: j += 2; continue
            if c == "{" and "$" in pre:
                if s[j + 1:j + 2] == "{": j += 2; continue
                d = 1; j += 1
                while j < n and d:
                    if s[j] == "{": d += 1
                    elif s[j] == "}": d -= 1
                    elif s[j] == '"' or (s[j] in "$@" and re.match(r'[$@]+"', s[j:j + 4])): j = string(j); continue
                    j += 1
                continue
            if c == "\n" and "@" not in pre: return j
            j += 1
        return n
    i = 0
    while i < n:
        c = s[i]
        if c == "/" and s[i + 1:i + 2] == "/":
            e = s.find("\n", i); e = n if e < 0 else e
            coms.append((i, e)); blank(i, e); i = e
        elif c == "/" and s[i + 1:i + 2] == "*":
            e = s.find("*/", i); e = n if e < 0 else e + 2
            coms.append((i, e)); blank(i, e); i = e
        elif c == '"' or (c in "$@" and re.match(r'[$@]+"', s[i:i + 4])):
            e = string(i); blank(i, e); i = e
        elif c == "'":
            m = re.match(r"'(\\.[^']*|[^'\\])'", s[i:i + 12])
            e = i + (m.end() if m else 1); blank(i, e); i = e
        else: i += 1
    return "".join(o), coms

TYPE = re.compile(r"\b(class|struct|record|interface|enum)\s+(?:struct\s+|class\s+)?(\w+)")
def members(m):
    """(qualified name, start, end, kind) for every member, kind t(ype) m(ethod) f(ield)"""
    out, stack, b, i, n = [], [], 0, 0, len(m)       # stack: open containers (name or None for a body), start
    par = 0
    def inside(): return all(x[0] is not None for x in stack)
    def add(a, e):
        h = m[a:e]; k = len(h) - len(h.lstrip()); a += k; h = h.strip().rstrip(";")
        if not h or h.startswith(("using ", "namespace ", "#")): return
        sig = re.split(r"=>|(?<![=!<>])=(?!=)|\{", h)[0]
        MOD = r"(?!(?:public|private|internal|protected|static|readonly|override|virtual|abstract|async|unsafe|extern|new|partial|sealed|ref|const)\b)"
        mm = re.search(r"\b" + MOD + r"(\w+)\s*(?:<[^()]*>)?\s*\(", re.sub(r"^\s*(\[[^\]]*\]\s*)+", "", sig))
        nm = mm.group(1) if mm else (re.findall(r"\w+", sig) or ["?"])[-1]
        q = ".".join([x[0] for x in stack if x[0]] + [nm])
        kind = "m" if mm or "{" in h or "=>" in h else "f"
        out.append((q, a, e, kind))
    while i < n:
        c = m[i]
        if c in "([": par += 1
        elif c in ")]": par -= 1
        elif c == "{":
            h = m[b:i]
            if inside() and par == 0:
                t = TYPE.search(h)
                if t or re.match(r"\s*namespace\b", h):
                    nm = t.group(2) if t else ""
                    stack.append((nm, b)); b = i + 1
                    i += 1; continue
            stack.append((None, b))
        elif c == "}" and stack:
            nm, st = stack.pop()
            if nm is None:
                if inside() and par == 0: 
                    r = re.match(r"\s*(=[^>=][^;]*)?;?", m[i + 1:i + 400])
                    e = i + 1 + (r.end() if r and r.group(1) else 0)
                    k = re.match(r"\s*(=[^>=]|;)", m[i + 1:i + 60])
                    if k:                                    # an initializer: runs to the ';'
                        e = m.find(";", i + 1) + 1 or i + 1
                    add(st, e); b = e; i = e; continue
            else:
                a = st + len(m[st:i]) - len(m[st:i].lstrip())
                out.append((".".join([x[0] for x in stack if x[0]] + [nm]), a, i + 1, "t")); b = i + 1
        elif c == ";" and inside() and par == 0:
            add(b, i + 1); b = i + 1
        i += 1
    return out

def main(a):
    com, fld = "--comments" in a, "--fields" in a
    mx = int(a[a.index("--max") + 1]) if "--max" in a else 220
    a = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1] == "--max")]
    files = [a[0]] if os.path.isfile(a[0]) else sorted(os.path.join(r, f) for r, d, fs in os.walk(a[0])
             if not re.search(r"/(bin|obj)(/|$)", r) for f in fs if f.endswith(".cs"))
    want = a[1:]
    if not want and len(files) > 1: sys.exit("[peek] a folder needs member names: peek FOLDER NAME ...")
    left, seen, skipped = mx, set(), 0
    for f in files:
        s = open(f, encoding="utf-8-sig", errors="replace").read()
        if want and not any(w.split(".")[-1] in s for w in want): continue
        m, coms = mask(s); ms = members(m)
        ln = lambda p: s.count("\n", 0, p) + 1
        if not want:
            for q, st, e, k in sorted(ms, key=lambda x: x[1]):
                if k == "f" and not fld: continue
                print(f"{ln(st):5}-{ln(e - 1):<5} {'type ' if k == 't' else ''}{q}")
            print(f"[peek] {len(s.splitlines())} lines, {sum(e - st for st, e in coms) * 100 // max(1, len(s))} % comments"); return
        for q, st, e, k in sorted(ms, key=lambda x: x[1]):
            hit = [w for w in want if q == w or q.endswith("." + w)]
            if not hit: continue
            seen.update(hit)
            code = list(s)
            cut = set()
            if not com:
                for x, y in coms:
                    if x >= e or y <= st: continue
                    cut.update(range(ln(x), ln(y - 1) + 1))
                    for p in range(x, y):
                        if code[p] != "\n": code[p] = " "
            L = "".join(code).split("\n"); a1, b1 = ln(st), ln(e - 1)
            print(f"== {os.path.basename(f)}:{a1}-{b1} {q}")
            for i in range(a1, b1 + 1):
                t = L[i - 1].rstrip()
                if not t.strip(): continue
                if left <= 0: skipped += 1; continue
                print(f"{i}\t{t}{'  //…' if i in cut else ''}"); left -= 1
    for w in want:
        if w not in seen: print(f"[peek] no member {w!r} (peek FILE.cs for the outline)")
    if skipped: print(f"[peek] cut: {skipped} more lines; ask for fewer names or --max N")

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"): sys.exit(__doc__)
    main(sys.argv[1:])
