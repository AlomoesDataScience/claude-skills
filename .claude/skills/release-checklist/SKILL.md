---
name: release-checklist
description: "Ship a build the same way in every project: The user's go, branch and version, clean build, suite once, licence notices, self-contained publish, smoke test, SHA256SUMS, notes, prerelease upload. Use before packing or publishing a release."
keywords: "release, release checklist, ship, publish, build release, dotnet publish, self-contained, aot, native aot, zip, tar.gz, checksum, sha256, SHA256SUMS, release notes, version, tag, github release, gh release, itch.io, prerelease, notices, THIRD-PARTY-NOTICES, smoke test, demo build"
---

# Release checklist - every release, every project, same steps

**Origin:** drafted by skillspam1 2026-12-07 from the user's ask to fill out obvious best practices. Generalises the 4X engine's release
recipe (engine4x-dev, release step) and the licence rule (memory `license-rule.md`, the user 2026-11-16: "We need to respect the
liscense") so every project ships the same way.

## The method (tick each; a skipped step is written in the release notes)
1. **The user's go for this release** (irreversible: it goes public or to a client). Without it, build and pack locally only.
2. **Version and branch.** Pick the version (next after the last tag of that repo; prerelease while unreviewed). Release from the
   wip or version branch, never from unreviewed main. Record branch and commit (`git rev-parse --short HEAD`); the tree is clean
   or the uncommitted files are listed.
3. **Clean build** in Release through the build lock (`dbuild.sh`, worker-merge/scripts). Zero errors; new warnings read.
4. **Tests once:** the full suite once (micro-tests rule), guard hashes, plus the project's view or layout check if it has a UI.
   New failures = no release.
5. **Licences** (license-check): `licensecheck.py` on the dependency list; `THIRD-PARTY-NOTICES.md` and `licenses/` beside the
   binary; our own LICENSE included. GPL, non-commercial or unclear = stop and ask the user.
6. **Publish per target** (linux-x64, win-x64): self-contained so players need no runtime; AOT only where the project has proven
   it (trim warnings read, reflection-based JSON checked). Never ship Debug builds or `bin/` folders.
7. **Smoke test the packed output, not the build folder:** unpack into a fresh temp folder (`/tmp/<slug>-scratch/`), start it, load
   the default scenario, close cleanly; the Windows build at least opens under Wine if no Windows box. Check for missing data files.
8. **Contents check:** no saves, logs, personal paths, secrets (secrets-privacy scan), or someone else's game assets in a public
   build; file list printed and read.
9. **Checksums:** `sha256sum * > SHA256SUMS.txt` in the release folder, after the archives are final.
10. **Release notes:** version, branch, commit, "not reviewed, not on main" while true, what changed since the last release's commit
    (git log between the two), known problems, the checks run with their result lines.
11. **Upload** as a prerelease to the repo the repo map names (`gh release create vX -R <repo> --target <branch> --prerelease
    --notes-file ...` with the archives and SHA256SUMS). Old builds live as GitHub releases, not in the workspace archive.
12. **After:** link and version into the project doc and the checklist (checklists), tell the user in one line with the link
    (tell-where), nothing left running.

## Per project
- 4X engine: engine4x-dev release step (publish command, `release/vX/`, repo galaxy-4x-engine-demo).
- Political Wiki: `release.sh` in the project folder makes the Windows zip; client work, neutral wording, private repo.
- Sprite Studio (Dominions 6/spritestudio): `tools/release.py` (spritestudio roadmap memory).
- Heresiarch: demo builds go to its repo's releases (memory `github-repos.md`).

## Fails when
- The project has a store's own pipeline (itch.io butler, Steam): follow theirs, keep steps 1, 4, 5, 8, 10.
- A hotfix is urgent: still steps 1, 4 (named checks only, said in the notes), 5, 9.

## Related skills
license-check (notices), engine4x-dev (4X recipe), git-hygiene (branches, tags), secrets-privacy (contents scan), micro-tests
(suite once), checklists (tick after), tell-where (report the link), delegate (irreversible steps).
