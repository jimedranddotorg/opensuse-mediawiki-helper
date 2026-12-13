# openSUSE Wiki Translation & Synchronization Workflow

Practical steps for translating an article from `en.opensuse.org` (or another origin wiki) onto a target openSUSE language wiki and keeping existing translations current.

## 1. Inspect Source & Target Before Translating

1. **Fetch the English source** (or origin subdomain):
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "SDB:Example" --lang en
   ```
2. **Check whether a translation already exists** on the target subdomain (search both the English title and localized keywords):
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "Example" --lang de
   ```
3. **Audit templates on the target wiki**:
   Check every `{{Template}}` used in the source page against the target subdomain:
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py template Usershell --lang de
   ```
   - When the target wiki uses a localized template name (`it:Template:Aggiorna` for `Update`, `it:Template:Espandi` for `Expand`, `de:Vorlage:Version_note`), use the target's real name.
   - When a newer English template (`{{AppCard}}`, `{{Zypper}}`, `{{Alert}}`) is missing on the target wiki, replace it with a verified target template or plain MediaWiki markup (`<syntaxhighlight lang="bash">`, `wikitable`, `{{Info}}`) so the page has no red template links.
4. **Verify target categories**:
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "SDB" --lang de
   ```
   MediaWiki accepts canonical English `Category:` everywhere, though local aliases (`Kategorie:`, `Catégorie:`, `Categoría:`) are standard on those subdomains and the category name itself must match an existing category on that wiki.

## 2. Translation & Localization Rules

### Leave Untranslated
- **openSUSE brand**: Always `openSUSE` (never `OpenSUSE` or `openSuSE`).
- **Distribution and product names**: `Tumbleweed`, `Slowroll`, `Leap`, `MicroOS`, `Aeon`, `Kalpa`, `Agama`, `YaST`, `Myrlyn`, `Open Build Service (OBS)`, `Snapper`.
- **CLI commands, flags, package names, paths, env vars**: `zypper dup`, `transactional-update`, `/etc/zypp/repos.d/`, `systemctl enable --now`.
- **Safe placeholders**: Keep `<username>` (or a clearly explained localized placeholder in angle brackets) and `/dev/sdX` (never change `/dev/sdX` to `/dev/sda`).
- **MediaWiki syntax and parser functions**: `{{#if:}}`, `__TOC__`, `<syntaxhighlight lang="bash">`, `{{!}}`.
- **File names**: Keep exact `[[File:Icon-info.png|...]]` filenames; translate only the human-readable caption at the end of `[[File:...|thumb|Localized caption]]`.

### Localize Cleanly
- **Prose and headings**: Write natural, neutral third-person technical language in the target language. Avoid stiff word-for-word calques and AI puffery.
- **Section titles**: Match the target wiki's standard headings (`== See also ==` becomes `== Siehe auch ==` on `de`, `== Voir aussi ==` on `fr`, `== Lihat pula ==` in Indonesian, `== 関連項目 ==` on `ja`, `== 参见 ==` on `zh`).
- **Internal links**: Link to the localized page if it exists; otherwise link to English via `[[:en:Page Title|Localized Label]]`.
- **Namespace prefix**: Canonical English prefixes (`SDB:`, `Portal:`, `HCL:`, `Help:`, `Category:`, `Template:`) work everywhere, and localized aliases (`Hilfe:`, `Aide:`, `Ayuda:`, `Справка:`) work where configured; match the style already used on that subdomain.

## 3. Syncing an Outdated Translation

When updating an older localized page to match newer `en.opensuse.org` edits:
1. Fetch both the current `en` source and the existing target page with `wiki_lookup.py`.
2. Compare technical details: distro versions, updated commands (`YaST` to `Agama`/`zypper`/`systemctl`), `{{Knowledge}}` lists, and new troubleshooting sections.
3. Keep solid existing localized wording where the technical facts did not change, and rewrite outdated parts cleanly.
4. Remove stale `{{Update|...}}` or `{{Obsolete}}` tags once verified against current openSUSE releases.

## 4. Attribution & Edit Summaries

Always note the source revision or date so later translators know how current the page is:
- **New translation (target wiki)**: `Translate from en:SDB:Example (synced 2026-12-14)`
- **Sync update (target wiki)**: `Sync with en:SDB:Example (update Leap 16.0 and MicroOS transactional-update steps)`
- **Reciprocal interwiki (on `en.opensuse.org`)**: `Add [[de:SDB:Beispiel]] interwiki link`
