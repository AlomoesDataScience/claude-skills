"""secretscan.py - scan files for things that look like secrets or personal details (secrets-privacy skill).

Usage:
  python3 -I secretscan.py PATH [PATH ...]      scan files (folders are walked; .git, bin, obj, node_modules skipped)
  python3 -I secretscan.py --emails PATH ...    also report email addresses (off by default: many docs cite authors)
Prints one line per hit: file:line kind  <masked excerpt>. The secret itself is never printed in full (first 4 chars + ***).
Exit 0 = no hits, 1 = hits, 2 = usage. No arguments = this help.
Fails when: a secret has no recognisable pattern (a plain word as a password); binary files are skipped.
"""
import os
import re
import sys

PATTERNS = [
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY")),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("openai-style-key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("discord-token", re.compile(r"\b[MN][A-Za-z\d]{23,25}\.[\w-]{6}\.[\w-]{27,}\b")),
    # ("assignment", re.compile(r"(?i)\b(?:api[_-]?key|secret|password|passwd|token|auth[_-]?token|client[_-]?secret)\b\s*[:=]\s*['\"]?([^\s'\"]{8,})")),
    #   as it was (value must start with a letter or digit: backticks and slashes in docs were false hits, 2026-12-07)
    ("assignment", re.compile(r"(?i)\b(?:api[_-]?key|secret|password|passwd|token|auth[_-]?token|client[_-]?secret)\b\s*[:=]\s*['\"]?([A-Za-z0-9][^\s'\"`]{7,})")),
]
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
BAD_NAMES = re.compile(r"(?i)(^\.env(\..*)?$|^id_(rsa|ed25519|ecdsa)$|\.pem$|\.p12$|\.pfx$|credentials\.json$|settings\.local\.json$)")
SKIP_DIRS = {".git", "bin", "obj", "node_modules", "__pycache__", ".venv"}
PLACEHOLDER = re.compile(r"(?i)(x{4,}|\*{3,}|<[^>]+>|\$\{?[A-Z_]+\}?|your[_-]|example|placeholder|changeme|dummy)")


def mask(s):
    return s[:4] + "***" if len(s) > 4 else "***"


def files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for n in names:
                    yield os.path.join(root, n)
        elif os.path.isfile(p):
            yield p


def scan(path, emails):
    hits = []
    if BAD_NAMES.search(os.path.basename(path)):
        hits.append((0, "secret-file-name", os.path.basename(path)))
    try:
        with open(path, "rb") as f:
            data = f.read(4_000_000)
    except OSError:
        return hits
    if b"\0" in data[:8000]:
        return hits
    text = data.decode("utf-8", "replace")
    for i, line in enumerate(text.splitlines(), 1):
        for kind, rx in PATTERNS:
            for m in rx.finditer(line):
                val = m.group(1) if m.groups() else m.group(0)
                if kind == "assignment" and PLACEHOLDER.search(val):
                    continue
                hits.append((i, kind, mask(val)))
        if emails:
            for m in EMAIL.finditer(line):
                if "noreply" not in m.group(0):
                    hits.append((i, "email", mask(m.group(0))))
    return hits


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    emails = "--emails" in argv
    paths = [a for a in argv if a != "--emails"]
    total = 0
    for p in files(paths):
        for line, kind, excerpt in scan(p, emails):
            print(f"{p}:{line} {kind}  {excerpt}")
            total += 1
    print(f"{total} hit(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
