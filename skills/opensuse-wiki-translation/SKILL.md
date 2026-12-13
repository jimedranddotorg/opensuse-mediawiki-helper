---
name: opensuse-wiki-translation
description: Translate, localize, and synchronize MediaWiki articles across openSUSE language wikis (en.opensuse.org, de.opensuse.org, es.opensuse.org, fr.opensuse.org, ja.opensuse.org, zh.opensuse.org, id, etc.) and manage interwiki links ({{IW}} and [[lang:Title]]). Use when translating an openSUSE Wiki page into another language, syncing outdated translations with en.opensuse.org, or fixing broken templates/interwiki links across openSUSE language subdomains.
---

# openSUSE Wiki Translation & Multilingual Sync

Translate and sync articles across **openSUSE's separate language-subdomain wikis**.

> **Architecture note**: Unlike Wikimedia projects, `en.opensuse.org` does **not** run the MediaWiki `Translate` extension (`<translate>`, `<languages/>`, and `<!--T:1-->` do not exist here). Localized openSUSE Wiki pages live on separate subdomains (`de.opensuse.org`, `es.opensuse.org`, `fr.opensuse.org`, `ja.opensuse.org`, `zh.opensuse.org`, etc.) linked by interwiki tags.

## Workflow

1. **Confirm the target subdomain and interwiki prefix.**
   Check [`references/language-wikis-and-interwiki.md`](references/language-wikis-and-interwiki.md) for the live list of openSUSE language wikis and registered interwiki prefixes, and verify reachability with `wiki_lookup.py`:
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py interwikis`
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<Title>" --lang <target>`

2. **Fetch the source page and audit target templates and categories.**
   Pull the latest source wikitext from `en.opensuse.org` (or another source `--lang`):
   `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<Source Title>" --lang en`
   Read [`references/translation-workflow.md`](references/translation-workflow.md), then check every template transcluded by the source page against the target wiki. Some language wikis localize template names (`de:Vorlage:...`, `it:Template:Aggiorna`) or lack newer English templates (`{{AppCard}}`, `{{Zypper}}`).

3. **Write natural, plain technical prose in the target language.**
   - Keep `openSUSE` spelling exact, and leave CLI commands, file paths (`/etc/zypp/...`), systemd unit names, package names, and safe placeholders (`<username>`, `/dev/sdX`) untranslated.
   - Keep `{{Lowercase title}}` when the target title starts with `openSUSE` (verify the template exists on the target subdomain first).
   - Translate prose, headings, UI labels (matching official openSUSE/KDE/GNOME localizations when known), table headers, and visible link text into natural idiomatic technical prose. Avoid robotic literal calques, promotional puffery, or AI filler.
   - Point internal links to existing pages on the target wiki, or use `[[:en:Page Title|Localized label]]` when no localized page exists yet.
   - Keep `Help:Style` formatting intact (`==` top headings, `----` separators, neutral third-person voice, Code of Conduct compliance).

4. **Add interwiki links and attribution edit summaries.**
   - Put interwiki links at the very bottom of the translated page after `[[Category:...]]` lines (for example, `[[en:Source Title]]`). Use `{{IW}}` or `{{IW|Exact title}}` only when every linked wiki shares the exact same page title.
   - Provide the reciprocal interwiki line (`[[<lang>:Localized Title]]`) for `en.opensuse.org` if `<lang>` is registered in `en.opensuse.org`'s `interwikimap`.
   - Ship short edit summaries for both the target translation (citing the source page and sync date) and any reciprocal interwiki edit.
