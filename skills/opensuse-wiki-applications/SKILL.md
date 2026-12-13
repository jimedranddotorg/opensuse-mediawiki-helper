---
name: opensuse-wiki-applications
description: Author and update Main-namespace application and software overview pages on openSUSE Wiki (en.opensuse.org). Use when creating or updating software articles with Template:Application, {{AppCard}}, {{AppStream}}, {{Zypper}}, {{OCI}}, Flatpak/Flathub instructions for Aeon/Kalpa, or application troubleshooting and Known issues sections.
---

# openSUSE Wiki Application Pages

Author and maintain **software & application overview articles** in the **`Main` namespace** of `en.opensuse.org` using the verified `Template:Application` layout (`{{AppCard}}`, `{{AppStream}}`, `{{Zypper}}`, `{{OCI}}`).

## Workflow & Completion Criteria

Follow these steps in order:

1. **Check for an existing application page**:
   - Search the `Main` namespace first (`namespace=0`):
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<AppName>"`
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<AppName>" --namespace 0`
   - Verify whether the page title starts with `openSUSE` (add `{{Lowercase title}}` if so).
   - *Completion criterion*: Exact Main-namespace title confirmed; existing page inspected if updating.

2. **Consult [`references/application-pages.md`](references/application-pages.md)**:
   - Gather accurate metadata for `{{AppCard}}` (`name`, `package`, `icon`, `screenshot`, `description`, `developer`, `license` using SPDX identifiers).
   - Identify the exact RPM package name(s) for `{{Zypper|...}}`, AppStream ID for `{{AppStream|...}}` (from `/usr/share/metainfo/*.appdata.xml`), and Flatpak ID for immutable desktops (`Aeon`, `Kalpa`).
   - *Completion criterion*: Package names, AppStream/Flatpak IDs, and license metadata verified.

3. **Draft the application article**:
   - Follow `Template:Application` section order: `{{AppCard}}` → concise intro + feature bullets → `== Installation ==` → `== Configuration ==` → `== Getting started ==` → `== Troubleshooting ==` → `== Known issues ==` → `== See also ==` → `== External links ==`.
   - Separate mutable (`{{Zypper|...}}`) and immutable (`Flatpak` / `transactional-update`) installation instructions cleanly. Pair any `{{OCI|...ymp}}` 1-Click Install link with a `zypper` CLI command.
   - Keep `== Troubleshooting ==` concise and link complex workarounds to `[[SDB:...]]` pages; link unresolved defects in `== Known issues ==` via `{{Bug|number}}`.
   - End with `[[Category:Applications]]` (plus verified topic categories such as `Category:Multimedia`, `Category:Development`, etc.) and `{{IW}}` only if localized wikis share the exact same application name.
   - *Completion criterion*: Complete copy-paste-ready wikitext, verified categories, lint pass, and concise MediaWiki edit summary.
