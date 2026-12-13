---
name: opensuse-wiki-sdb
description: "Author, update, and audit openSUSE Support Database (SDB:) HOWTO and troubleshooting articles on en.opensuse.org. Use when writing or refactoring SDB: pages, bug workarounds, driver/codec/third-party repo guides, dual zypper and transactional-update procedures, or verifying SDB: structure and root-command safety."
---

# openSUSE Support Database (`SDB:`) Authoring

Write, modernize, and verify **Support Database (`SDB:`)** articles on `en.opensuse.org` in full compliance with `SDB:Howto`, `Template:SDB article`, `Help:Style`, and `Help:Namespace`.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Confirm `SDB:` namespace fit and check existing HOWTOs**:
   - Use `SDB:` for troubleshooting, HOWTOs, bug workarounds, hardware/driver setup, and third-party/unsupported procedures (Packman, OBS `home:*`, `opi`, proprietary drivers). Standard supported distribution overview pages belong in the `Main` namespace instead.
   - Search existing `SDB:` pages before drafting to avoid duplicating effort:
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<topic>" --namespace 100`
   - *Completion criterion*: Exact `SDB:<Clear short title>` confirmed with no duplicate existing article.

2. **Consult [`references/sdb-structure-and-safety.md`](references/sdb-structure-and-safety.md)**:
   - Choose the right `SDB:Howto` structure: **Situation → Procedure → See also** (task/HOWTO) or **Symptom → Cause → Solution → See also** (fault diagnosis).
   - Apply the dual-platform rule when procedures differ between **mutable** (`Tumbleweed`, `Slowroll`, `Leap 15.6/16.0` using `zypper`) and **immutable** (`MicroOS`, `Aeon`, `Kalpa` using `transactional-update` + reboot / Flatpak / Distrobox).
   - *Completion criterion*: Structure, tested versions for `{{Knowledge}}`, and distro variants are selected.

3. **Draft safe, copy-paste-resilient wikitext**:
   - Place `{{SDB navbar}}` and `{{Knowledge|...|...|...}}` at the top.
   - Present the easiest reliable method alongside a fast CLI method in subsections (`=== Using the command line ===`). Avoid obsolete pre-systemd commands (`rc*`, `SuSEfirewall2`, `ifconfig`, `chkconfig`).
   - Enforce inexperienced-user safety (`Help:Style`): use `/dev/sdX` (never `/dev/sda`), `<username>`, and a `{{Warning|...}}` banner before destructive root operations (`dd`, `rm -rf`, `fdisk`, `mkfs`, `wipefs`) or third-party OBS/Packman repo additions.
   - Use `{{Usershell|command=...}}`, `{{Rootshell|command=...}}`, `{{Zypper|...}}`, or `<syntaxhighlight lang="bash">` (escaping `|` inside template params as `{{!}}`).
   - Add verified `[[Category:SDB:...]]` lines at the bottom (`python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "SDB"`).
   - *Completion criterion*: Complete `SDB:` wikitext with verified categories, no Wikipedia-only templates or `<ref>` tags, and a concise MediaWiki edit summary.

4. **Lint before finishing**:
   - Run `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py lint <draft.wiki> --verify-templates` if writing to a file, and resolve all errors and warnings.
   - *Completion criterion*: Zero lint errors; safe placeholders, categories, and edit summary confirmed.
