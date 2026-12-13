---
name: opensuse-wiki-sdb
description: "Author, update, and audit openSUSE Support Database (SDB:) HOWTO and troubleshooting articles on en.opensuse.org. Use when writing or refactoring SDB: pages, bug workarounds, driver/codec/third-party repo guides, dual zypper and transactional-update procedures, or verifying SDB: structure and root-command safety."
---

# openSUSE Support Database (`SDB:`) Authoring

Write, modernize, and check **Support Database (`SDB:`)** guides on `en.opensuse.org` following `SDB:Howto`, `Template:SDB article`, `Help:Style`, and `Help:Namespace`.

## Steps

1. **Check namespace fit and existing `SDB:` guides.**
   `SDB:` is for troubleshooting, HOWTOs, bug workarounds, hardware/driver setup, and third-party or unsupported procedures (Packman, OBS `home:*`, `opi`, proprietary drivers). Standard supported distribution overview pages belong in `Main` instead.
   Search namespace `100` before creating a new page:
   `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<topic>" --namespace 100`

2. **Pick the structure and distro coverage.**
   Read [`references/sdb-structure-and-safety.md`](references/sdb-structure-and-safety.md) and choose one of the two `SDB:Howto` layouts:
   - **Situation / Procedure / See also** for task HOWTOs
   - **Symptom / Cause / Solution / See also** for fault diagnosis
   When commands differ between mutable systems (`Tumbleweed`, `Slowroll`, `Leap 15.6/16.0` using `zypper`) and immutable systems (`MicroOS`, `Aeon`, `Kalpa` using `transactional-update` + reboot, Flatpak, or Distrobox), split them into clear subsections.

3. **Draft safe, plain wikitext.**
   - Start with `{{SDB navbar}}` and `{{Knowledge|...|...|...}}`.
   - Show the simplest working method alongside a fast CLI method (`=== Using the command line ===`). Skip obsolete pre-systemd commands (`rc*`, `SuSEfirewall2`, `ifconfig`, `chkconfig`).
   - Keep prose direct and practical: skip promotional filler, AI puffery, staged contrasts, and invented package names or Bugzilla IDs.
   - Protect copy-paste readers: use `/dev/sdX` (never `/dev/sda`), `<username>`, and a `{{Warning|...}}` banner before destructive root commands (`dd`, `rm -rf`, `fdisk`, `mkfs`, `wipefs`) or third-party repo additions.
   - Format commands with `{{Usershell|command=...}}`, `{{Rootshell|command=...}}`, `{{Zypper|...}}`, or `<syntaxhighlight lang="bash">`, escaping literal `|` inside template parameters as `{{!}}`.
   - Add verified `[[Category:SDB:...]]` lines at the bottom (`python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "SDB"`).

4. **Lint before handing off.**
   Run `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py lint <draft.wiki> --verify-templates` on local files, fix any errors or warnings, and include a one-line MediaWiki edit summary.
