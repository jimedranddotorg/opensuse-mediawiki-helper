---
name: opensuse-wiki-translation
description: Translate, localize, and synchronize MediaWiki articles across openSUSE language wikis (en.opensuse.org, de.opensuse.org, es.opensuse.org, fr.opensuse.org, ja.opensuse.org, zh.opensuse.org, id, etc.) and manage interwiki links ({{IW}} and [[lang:Title]]). Use when translating an openSUSE Wiki page into another language, syncing outdated translations with en.opensuse.org, or fixing broken templates/interwiki links across openSUSE language subdomains.
---

# openSUSE Wiki Translation & Multilingual Sync

Translate and synchronize articles across **openSUSE's separate language-subdomain wikis**.

> **Critical architectural fact**: Unlike Wikimedia projects, `en.opensuse.org` does **not** run the MediaWiki `Translate` extension (`<translate>`, `<languages/>`, `<!--T:1-->` are absent). Multilingual openSUSE Wiki pages live on separate subdomains (e.g., `de.opensuse.org`, `es.opensuse.org`, `fr.opensuse.org`, `ja.opensuse.org`, `zh.opensuse.org`) connected by **interwiki links**.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Verify target wiki subdomain and interwiki prefix**:
   - Consult [`references/language-wikis-and-interwiki.md`](references/language-wikis-and-interwiki.md) for the verified list of openSUSE language subdomains and registered interwiki prefixes.
   - Check live reachability and interwiki configuration with `wiki_lookup.py` (from the sibling `opensuse-wiki-writing` skill):
     - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py interwikis`
     - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<Title>" --lang <target>`
   - *Completion criterion*: Source wiki (`en` or another origin), target language subdomain, and whether an existing translated page already exists are confirmed.

2. **Fetch source wikitext and audit target templates/categories**:
   - Fetch the latest source article from `en.opensuse.org` (or source `--lang`):
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<Source Title>" --lang en`
   - Read [`references/translation-workflow.md`](references/translation-workflow.md) for localized template verification, category mapping, and branding rules.
   - Check whether each template transcluded by the source article actually exists on the target subdomain (some language wikis localize template names, e.g., `de:Vorlage:...`, `it:Template:Aggiorna`, or lack newer `en` templates such as `{{AppCard}}` or `{{Zypper}}`).
   - *Completion criterion*: Source wikitext fetched; every template and category planned for the target wiki is verified or replaced with a target-compatible equivalent.

3. **Translate & localize accurately**:
   - Preserve exact openSUSE branding (`openSUSE`, never `OpenSUSE`/`openSuSE`), CLI commands, file paths (`/etc/zypp/...`), systemd unit names, package names, and safe placeholders (`<username>`, `/dev/sdX`).
   - Keep `{{Lowercase title}}` when the target title starts with `openSUSE` (verify the template name on the target wiki first).
   - Localize prose, headings, UI labels (matching official openSUSE/KDE/GNOME translations where available), table headers, and visible link labels — keep target links pointing to existing pages on the target wiki or `[[:en:...|...]]` when no local equivalent exists.
   - Preserve `Help:Style` structure (level-2 `==` headings, `----` separators, neutral third-person tone, Code of Conduct compliance).
   - *Completion criterion*: Natural, technically accurate translation with intact wikitext syntax and zero broken target-wiki templates.

4. **Update interwiki links and produce attribution edit summaries**:
   - Place interwiki links at the very bottom of the target page (after `[[Category:...]]` lines), e.g., `[[en:Source Title]]` plus any other verified translations — or `{{IW}}` / `{{IW|Exact title}}` **only** when the title is identical across all linked wikis.
   - Also provide the reciprocal interwiki line (`[[<lang>:Localized Title]]`) to add to the source page on `en.opensuse.org` (only if `<lang>` is registered in `en.opensuse.org`'s `interwikimap`).
   - Provide concise MediaWiki edit summaries for both the target translation (citing the source language/page and sync date) and any reciprocal interwiki update on `en.opensuse.org`.
   - *Completion criterion*: Target wikitext, reciprocal interwiki snippet (when applicable), and edit summaries are delivered together.
