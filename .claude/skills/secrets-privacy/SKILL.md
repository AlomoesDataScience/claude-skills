---
name: secrets-privacy
description: "Keep secrets and personal details out of code, commits, logs, skills and releases: where keys live, never echo them, scan with secretscan.py, rotate first on a leak. Use before commits, releases, exports or handling keys."
keywords: "secret, secrets, api key, token, password, credential, credentials, .env, private key, ssh key, oauth, gh auth, leak, leaked key, rotate, revoke, scan, secret scan, gitignore, personal details, email address, privacy, settings.local.json, cookie, keyring"
---

# Secrets handling - out of files, out of output, rotate on leak

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. Rests on standing rules: no secrets
in skills (write-skill: "No secrets ... anywhere"), never commit `.env`, credentials or `settings.local.json`, the user's personal details
stay private, and discord-logs' rule never to ask for his account token.

## The method
1. **Never ask for, type, print or store a secret** (API keys, tokens, passwords, cookies, private keys). If a task needs one,
   the user sets it up himself (a keyring, `gh auth login`, an env var in his own shell profile, a config file outside the workspace
   with mode 600) and Claude uses it by reference only. A command that would echo it (`env`, `cat ~/.config/...`, `set -x`) is
   not run; filter output (`env | cut -d= -f1`).
2. **Where secrets may live:** the system keyring, a tool's own auth store (gh), `~/.config/<tool>/` outside any repo, or an
   untracked `.env` listed in `.gitignore`. Never in code, a skill, memory, a plan, a log, a screenshot, a commit message or a
   release.
3. **Personal details are secrets too** for anything shared or public: The user's full name, email, address, account ids, local
   paths with his user name in exported files. In skills and public docs write "the user" or "the user" (skill-portability). His
   name in a project's own copyright line is his choice; don't copy it elsewhere.
4. **Scan before it leaves the PC:** before staging a commit, an export or a release, run `scripts/secretscan.py` on the files
   (or `git diff --cached --name-only | xargs secretscan.py`). Read each hit: a real secret blocks the step; a false hit is noted.
5. **Logs and test output:** don't log request headers, tokens or full URLs with keys; when a tool prints one, cut it before it
   is quoted in a report or notes.
6. **If a secret leaks** (committed, pushed, pasted into a public place):
   - Tell the user at once (andon); he **rotates or revokes** it first: removing it from history does not un-leak it.
   - Then remove it from the files going forward (a commit that drops it); rewriting pushed history is the user's call, never Claude's.
   - Record it as a nonconformity with how it got past the scan (continuous-improvement), and fix the scan or the rule.
7. **Outside services:** never put the user's name, email or project details in requests (User-Agent, URLs, payloads) unless he asks;
   use a generic client name (site-rules).

## Per project
- `scripts/secretscan.py PATH ...` - pattern scan (private key blocks, AWS/GitHub/Slack/OpenAI/Anthropic-style keys, generic
  `api_key=`/`password=`/`token=` assignments, `.env` and key files by name, email addresses). Exit 1 on hits. Usage in its docstring.
- Repos that hold client work (Political Wiki) or are public (claude-skills, Optimizations, CinemaTycoon): scan every push.

## Fails when
- A secret has no known pattern (a random word used as a password): the scan misses it; the rule in step 1 is the real guard.
- Patterns hit test fixtures or docs on purpose: mark the file in the notes rather than weakening the pattern.

## Related skills
skill-portability (personal details out of exported skills, export gate), git-hygiene (what to stage), release-checklist
(contents check), site-rules (no personal details to outside hosts), discord-logs (never ask for a token), continuous-improvement (NC on a leak).
