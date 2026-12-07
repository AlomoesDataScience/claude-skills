"""jsoncheck.py - strict checks for JSON data files (json-validation skill).

Usage:
  python3 -I jsoncheck.py FILE [FILE ...] [options]
Options:
  --no-floats                 report every non-integer number (sim data must be integers / fixed point)
  --require a,b,c             each record must have these fields
  --unique FIELD              FIELD must be unique across the records of each file
  --ref FIELD=OTHER:IDFIELD   every record's FIELD value (or each item, if a list) must exist as IDFIELD in OTHER
  --jsonc                     allow // and /* */ comments and trailing commas (for loaders that skip them, e.g.
                              System.Text.Json with JsonCommentHandling.Skip; the 4X combat files start with // lines)
  --records PATH              where the records are: a dotted key path (e.g. "weapons") when the top level is an object;
                              default: the top-level list, or the values of a top-level object of objects
Always checks: valid JSON (UTF-8), duplicate keys anywhere in the file.
Prints one line per problem (file: where: what) and a summary. Exit 0 = clean, 1 = problems, 2 = usage. No args = this help.
Fails when: records are nested deeper than one --records path; the check knows nothing of units (put them in field names).
"""
import json
import sys


JSONC = False


def strip_jsonc(text):
    """Drop // and /* */ comments outside strings, then trailing commas before } or ]."""
    out, i, n, in_str = [], 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 1
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
            out.append(c)
        elif text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        else:
            out.append(c)
        i += 1
    import re
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def load(path, problems):
    dups = []

    def hook(pairs):
        seen = set()
        for k, _ in pairs:
            if k in seen:
                dups.append(k)
            seen.add(k)
        return dict(pairs)

    try:
        with open(path, encoding="utf-8-sig") as f:
            # data = json.load(f, object_pairs_hook=hook)   as it was (jsonc option, 2026-12-07)
            text = f.read()
        data = json.loads(strip_jsonc(text) if JSONC else text, object_pairs_hook=hook)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        problems.append(f"{path}: parse: {e}")
        return None
    for k in dups:
        problems.append(f"{path}: duplicate key: {k!r} (the parser keeps only the last)")
    return data


def records(data, path_spec):
    node = data
    if path_spec:
        for part in path_spec.split("."):
            node = node.get(part, {}) if isinstance(node, dict) else {}
    if isinstance(node, list):
        return [(str(i), r) for i, r in enumerate(node)]
    if isinstance(node, dict) and node and all(isinstance(v, dict) for v in node.values()):
        return list(node.items())
    return []


def floats(node, where, out):
    if isinstance(node, float):
        out.append(where)
    elif isinstance(node, dict):
        for k, v in node.items():
            floats(v, f"{where}.{k}", out)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            floats(v, f"{where}[{i}]", out)


def opt(argv, name):
    vals = []
    while name in argv:
        i = argv.index(name)
        vals.append(argv[i + 1])
        del argv[i:i + 2]
    return vals


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    argv = list(argv)
    global JSONC
    JSONC = "--jsonc" in argv
    if JSONC:
        argv.remove("--jsonc")
    no_floats = "--no-floats" in argv
    if no_floats:
        argv.remove("--no-floats")
    require = [f for v in opt(argv, "--require") for f in v.split(",") if f]
    unique = opt(argv, "--unique")
    refs = opt(argv, "--ref")
    rec_path = (opt(argv, "--records") or [""])[0]
    problems = []
    ref_cache = {}
    for path in argv:
        data = load(path, problems)
        if data is None:
            continue
        if no_floats:
            out = []
            floats(data, "$", out)
            problems += [f"{path}: {w}: float in data" for w in out]
        recs = records(data, rec_path)
        for field in unique:
            seen = {}
            for rid, r in recs:
                v = r.get(field) if isinstance(r, dict) else None
                if v is not None and json.dumps(v) in seen:
                    problems.append(f"{path}: {rid}: {field}={v!r} repeats record {seen[json.dumps(v)]}")
                seen.setdefault(json.dumps(v), rid)
        for rid, r in recs:
            if not isinstance(r, dict):
                problems.append(f"{path}: {rid}: record is not an object")
                continue
            for field in require:
                if field not in r:
                    problems.append(f"{path}: {rid}: missing field {field!r}")
            for spec in refs:
                field, _, target = spec.partition("=")
                other, _, idf = target.partition(":")
                if (other, idf) not in ref_cache:
                    od = load(other, problems)
                    ids = set()
                    # for _, orr in records(od, rec_path) if od is not None else []:   as it was (bug: --records was applied to OTHER too, 2026-12-07)
                    for _, orr in records(od, "") if od is not None else []:
                        if isinstance(orr, dict) and idf in orr:
                            ids.add(json.dumps(orr[idf]))
                    ref_cache[(other, idf)] = ids
                v = r.get(field)
                for item in (v if isinstance(v, list) else [v] if v is not None else []):
                    if json.dumps(item) not in ref_cache[(other, idf)]:
                        problems.append(f"{path}: {rid}: {field}={item!r} not found as {idf} in {other}")
        print(f"{path}: {len(recs)} records")
    for p in problems[:200]:
        print(p)
    if len(problems) > 200:
        print(f"... {len(problems) - 200} more")
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
