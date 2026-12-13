---
name: opensuse-wiki-applications
description: Author and update Main-namespace application and software overview pages on openSUSE Wiki (en.opensuse.org). Use when creating or updating software articles with Template:Application, {{AppCard}}, {{AppStream}}, {{Zypper}}, {{OCI}}, Flatpak/Flathub instructions for Aeon/Kalpa, or application troubleshooting and Known issues sections.
---

# openSUSE Wiki Application Pages

Write and update **software overview articles** in the **`Main` namespace** of `en.opensuse.org` using the verified `Template:Application` layout (`{{AppCard}}`, `{{AppStream}}`, `{{Zypper}}`, `{{OCI}}`).

## Steps

1. **Check for an existing application page.**
   Look up namespace `0` before drafting:
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<AppName>"`
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<AppName>" --namespace 0`
   Add `{{Lowercase title}}` at the top if the page title begins with `openSUSE`.

2. **Collect verified metadata and install commands.**
   Read [`references/application-pages.md`](references/application-pages.md) for exact `{{AppCard}}`, `{{AppStream}}`, `{{Zypper}}`, and `{{OCI}}` parameters. Never invent RPM package names, AppStream IDs, `.ymp` links, or Bugzilla numbers; verify them or leave an explicit `<!-- TODO: verify ... -->` comment for the editor.

3. **Draft a concise, plain-prose application page.**
   - Follow `Template:Application` section order: `{{AppCard}}`, short factual intro and feature bullets, `== Installation ==`, `== Configuration ==`, `== Getting started ==`, `== Troubleshooting ==`, `== Known issues ==`, `== See also ==`, `== External links ==`.
   - Write plain technical prose rather than marketing copy (skip hype adjectives like "seamless", "robust", or "comprehensive").
   - Separate mutable (`{{Zypper|...}}`) and immutable (`Flatpak` for Aeon/Kalpa, or `transactional-update` only for CLI/base tools) install subsections. Pair any `{{OCI|...ymp}}` link with a `zypper` CLI command.
   - Keep `== Troubleshooting ==` short and link lengthy fixes to `[[SDB:...]]`; link open defects in `== Known issues ==` with `{{Bug|number}}`.
   - End with `[[Category:Applications]]` (plus verified topic categories) and `{{IW}}` only when localized wikis share the exact same title.
   - Lint local drafts with `wiki_lookup.py lint --verify-templates` and return a one-line MediaWiki edit summary.
