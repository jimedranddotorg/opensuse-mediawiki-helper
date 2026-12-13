# openSUSE Wiki Translation & Synchronization Workflow

Step-by-step guidance for translating an article from `en.opensuse.org` (or another source wiki) onto a target openSUSE language wiki and keeping existing translations synchronized.

## 1. Inspect Source & Target Before Translating

1. **Fetch the English source** (or origin wiki):
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "SDB:Example" --lang en
   ```
2. **Check if a translation already exists** on the target subdomain (search both the English title and localized keywords):
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "Example" --lang de
   ```
3. **Audit templates on the target wiki**:
   For every `{{Template}}` used in the source page, check whether the same template exists on the target subdomain:
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py template Usershell --lang de
   ```
   - If the target wiki uses a localized template name (e.g., `it:Template:Aggiorna` instead of `Update`, `it:Template:Espandi` instead of `Expand`, `de:Vorlage:Version_note`), use the target wiki's real template name.
   - If a newer `en` template (such as `{{AppCard}}`, `{{Zypper}}`, or `{{Alert}}`) is missing on the target wiki, fall back to a verified target template or clean MediaWiki markup (`<syntaxhighlight lang="bash">`, `wikitable`, `{{Info}}`) so the translated page never shows red template links.
4. **Verify target categories**:
   ```bash
   python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "SDB" --lang de
   ```
   Use the target wiki's localized category namespace and existing category names (e.g., `[[Kategorie:...]]` on `de`, `[[Catégorie:...]]` on `fr`, `[[Categoría:...]]` on `es`, or `[[Category:...]]` — MediaWiki accepts canonical English `Category:` everywhere, though local category *names* must match existing categories on that subdomain).

## 2. Translation & Localization Rules

### What MUST Stay Untranslated
- **openSUSE brand**: Always `openSUSE` (never `OpenSUSE`, `openSuSE`, etc.).
- **Distribution & product names**: `Tumbleweed`, `Slowroll`, `Leap`, `MicroOS`, `Aeon`, `Kalpa`, `Agama`, `YaST`, `Myrlyn`, `Open Build Service (OBS)`, `Snapper`.
- **CLI commands, flags, package names, paths, env vars**: `zypper dup`, `transactional-update`, `/etc/zypp/repos.d/`, `systemctl enable --now`.
- **Safe placeholders**: Keep `<username>` (or a clearly explained localized equivalent in angle brackets) and `/dev/sdX` (never change `/dev/sdX` to `/dev/sda`).
- **MediaWiki syntax & parser functions**: `{{#if:}}`, `__TOC__`, `<syntaxhighlight lang="bash">`, `{{!}}`.
- **File names**: Keep exact `[[File:Icon-info.png|...]]` filenames (translate only the human-readable caption at the end of `[[File:...|thumb|Localized caption]]`).

### What Should Be Localized
- **Article prose and headings**: Natural, idiomatic, neutral third-person technical language in the target language (no stiff literal calques).
- **Section titles**: Follow the target wiki's conventions (e.g., `== See also ==` → `== Siehe auch ==` on `de`, `== Voir aussi ==` on `fr`, `== Lihat pula ==` on Indonesian, `== 関連項目 ==` on `ja`, `== 参见 ==` on `zh`).
- **Internal links**: Point to the translated page on the target wiki if it exists; otherwise link to English with `[[:en:Page Title|Localized Label]]` or leave a sensible local title if part of a planned translation series.
- **Namespace prefix**: MediaWiki accepts canonical English prefixes (`SDB:`, `Portal:`, `HCL:`, `Help:`, `Category:`, `Template:`), and localized aliases (`Hilfe:`, `Aide:`, `Ayuda:`, `Справка:`) where configured — match the dominant convention of existing pages on the target subdomain.

## 3. Syncing an Outdated Translation

When updating an existing localized page to match newer `en.opensuse.org` edits:
1. Fetch both the current `en` source and the existing target page via `wiki_lookup.py`.
2. Diff structure and technical content (distro versions, deprecated commands like `YaST` → `Agama`/`zypper`, updated `{{Knowledge}}` versions, new troubleshooting subsections).
3. Preserve good existing localized phrasing where the underlying technical content did not change, and update outdated sections cleanly.
4. Remove stale `{{Update|...}}` or `{{Obsolete}}` banners once verified against current openSUSE releases.

## 4. Attribution & Edit Summaries

Always include clear edit summaries so future translators know which source revision was synced:
- **New translation (target wiki)**: `Translate from en:SDB:Example (synced 2026-12-14)`
- **Sync update (target wiki)**: `Sync with en:SDB:Example (update Leap 16.0 and MicroOS transactional-update steps)`
- **Reciprocal interwiki (on `en.opensuse.org`)**: `Add [[de:SDB:Beispiel]] interwiki link`
