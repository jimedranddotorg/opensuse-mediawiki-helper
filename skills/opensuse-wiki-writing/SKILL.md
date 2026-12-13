---
name: opensuse-wiki-writing
description: Draft, refactor, review, and lint MediaWiki articles for openSUSE Wiki (en.opensuse.org and language subdomains) across all namespaces (Main, SDB:, Portal:, HCL:, openSUSE:, Archive:, Book:, Help:, Category:, File:, User:). Use when writing or editing openSUSE Wiki pages, converting Markdown or docs into openSUSE wikitext, verifying existing wiki pages/categories/templates via en.opensuse.org/api.php, or auditing drafts against openSUSE Help:Style and Code of Conduct.
---

# openSUSE Wiki Writing

Author, refactor, and verify MediaWiki 1.37 wikitext for **openSUSE Wiki** (`en.opensuse.org` and sister language wikis). Every rule below reflects the live MediaWiki 1.37.6 installation, Chameleon (Bootstrap 4.1) skin, installed extensions, `Help:Style`, `openSUSE:Guiding principles`, and `Code of Conduct`.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Identify target namespace, article type, and distro scope**:
   - Classify the target namespace (`Main`, `SDB:`, `Portal:`, `HCL:`, `openSUSE:`, `Archive:`, `Book:`, `Help:`, `Category:`, `File:`, `User:`).
   - Identify applicable openSUSE distributions (`Tumbleweed`, `Slowroll`, `Leap 15.6`, `Leap 16.0`, `MicroOS`, `Aeon`, `Kalpa`) and whether the target uses mutable `zypper` or immutable `transactional-update`.
   - *Completion criterion*: Namespace, exact page title (no CamelCase, no colons inside titles outside the namespace prefix), and distro scope are established.

2. **Query the live wiki before drafting (read-only)**:
   - Run [`scripts/wiki_lookup.py`](scripts/wiki_lookup.py) against `en.opensuse.org/api.php` (or `--lang <code>` for localized wikis) to avoid duplicating existing articles, inventing non-existent templates, or creating red-linked categories:
     - `python3 scripts/wiki_lookup.py search "<topic>"` — check existing articles and `SDB:` HOWTOs.
     - `python3 scripts/wiki_lookup.py page "<Title>"` — inspect an existing page before refactoring.
     - `python3 scripts/wiki_lookup.py template "<Name>"` — confirm any non-standard template exists before transcluding it.
     - `python3 scripts/wiki_lookup.py categories "<prefix>"` — find real `[[Category:...]]` targets.
   - *Completion criterion*: Existing overlap checked; every planned template and category is verified (or explicitly flagged as a proposed new category with a description).

3. **Consult targeted references (progressive disclosure)**:
   - MediaWiki 1.37 syntax, tables, lists, links, installed vs. absent extensions (`SyntaxHighlight`, `ParserFunctions`, `CategoryTree`, `DynamicPageList`, `GitHub`; no `Cite`/`<ref>`, no `Scribunto`/Lua, no `Translate`) → read [`references/wikitext-syntax.md`](references/wikitext-syntax.md).
   - Tone, headings, `openSUSE` branding, `<username>` / `sdX` safety, categorization rules, `Code of Conduct`, and `openSUSE:Guiding principles` → read [`references/style-and-conduct.md`](references/style-and-conduct.md).
   - Namespace selection and official boilerplates (`Template:Article`, `Template:SDB article`, `Template:Portal`, `Template:Application`, `HCL:`, `Archive:`, `Book:`) → read [`references/namespaces-and-page-types.md`](references/namespaces-and-page-types.md).
   - Current openSUSE distribution names, `zypper` vs. `transactional-update`, `opi`, OBS, Agama vs. YaST, Flatpak/Distrobox → read [`references/distro-and-tooling.md`](references/distro-and-tooling.md).
   - Detailed template catalogs or creating/updating `Template:*` pages → use `opensuse-wiki-templates`.
   - Translating or syncing articles across openSUSE language subdomains → use `opensuse-wiki-translation`.
   - Dedicated `SDB:` troubleshooting/HOWTO workflows → use `opensuse-wiki-sdb`.
   - `Portal:` Chameleon Bootstrap card layouts & subpages → use `opensuse-wiki-portals`.
   - `HCL:` hardware compatibility tables & PCI/USB IDs → use `opensuse-wiki-hcl`.
   - Main-namespace software pages (`AppCard`, `AppStream`, `Zypper`, `OCI`) → use `opensuse-wiki-applications`.
   - Category design, `<categorytree>`, and `<DynamicPageList>` → use `opensuse-wiki-categories`.
   - Maintenance banners, `Archive:`, release updates, and page validation → use `opensuse-wiki-maintenance`.
   - Images, Tango icons, colors, `{{#github}}`, `InputBox`, RSS, and video embeds → use `opensuse-wiki-media-and-embeds`.

4. **Draft the wikitext**:
   - Start headings at level 2 (`== Heading ==`) and insert a horizontal rule (`----`) before each subsequent level-2 heading.
   - Place `{{Lowercase title}}` at the top if the page title begins with `openSUSE`.
   - Use neutral, concise, welcoming third-person prose compliant with the openSUSE Code of Conduct (avoid personal pronouns `I` / `We` in technical articles).
   - Use safe placeholders (`<username>`, `/dev/sdX`, never `/dev/sda`) in all shell examples; wrap commands with `{{Usershell}}`, `{{Rootshell}}`, `{{Zypper}}`, or `<syntaxhighlight lang="bash">` (escaping literal `|` inside template parameters as `{{!}}` and using `command=` when `=` appears).
   - Express references as inline external links `[https://... Label]` or under `== External links ==` (never `<ref>`, `<references/>`, `{{cite web}}`, or `{{reflist}}`, because the `Cite` extension is not installed on `en.opensuse.org`).
   - Add one or more verified `[[Category:...]]` lines at the bottom (one per line), followed by interwiki links (if any).
   - *Completion criterion*: Complete, copy-paste-ready wikitext draft with categories and no placeholder stubs unless explicitly requested.

5. **Lint and run the mandatory pre-publish checklist**:
   - Run `python3 scripts/wiki_lookup.py lint <draft.wiki> --verify-templates` on local drafts whenever a file is available, and fix every reported issue.
   - Confirm every gate passes before delivering the final output:
     - [ ] **Style & headings**: Level-2 (`==`) top headings only, `----` before level-2 sections, no links in headings, no `About`/`Introduction` first heading, exact `openSUSE` spelling (and `{{Lowercase title}}` when title starts with `openSUSE`).
     - [ ] **Conduct & safety**: Neutral, inclusive, respectful tone per `Code of Conduct`; root commands use safe placeholders (`sdX`, `<username>`) with `{{Warning}}` where destructive.
     - [ ] **Verified templates & extensions**: Every `{{Template}}` exists on `en.opensuse.org`; zero Wikipedia-only templates (`{{cite web}}`, `{{reflist}}`, `{{infobox ...}}`) and zero absent extension tags (`<ref>`, `<translate>`).
     - [ ] **Categories & links**: At least one verified `[[Category:...]]` at the bottom (one per line); internal links avoid unnecessary red links unless intentionally marking wanted pages.
     - [ ] **Edit summary included**: Provide a concise, informative MediaWiki **Edit summary** with every draft so the author can paste it directly when saving.
   - *Completion criterion*: All 5 checklist gates verified and a concise MediaWiki edit summary accompanies the wikitext.

## Output Contract

Always return:
1. **Target page & namespace** (recommended exact title).
2. **Complete wikitext** in a fenced `wikitext` code block, ready to paste into the MediaWiki editor.
3. **Suggested categories** (noting whether each was verified via `en.opensuse.org/api.php`).
4. **MediaWiki edit summary** (one clear line describing what was added/changed and why).
5. **Pre-publish verification notes** (any warnings, unverified templates, or distro caveats).
