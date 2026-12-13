---
name: opensuse-wiki-writing
description: Draft, refactor, review, and lint MediaWiki articles for openSUSE Wiki (en.opensuse.org and language subdomains) across all namespaces (Main, SDB:, Portal:, HCL:, openSUSE:, Archive:, Book:, Help:, Category:, File:, User:). Use when writing or editing openSUSE Wiki pages, converting Markdown or docs into openSUSE wikitext, verifying existing wiki pages/categories/templates via en.opensuse.org/api.php, or auditing drafts against openSUSE Help:Style, Code of Conduct, and anti-AI-slop standards.
---

# openSUSE Wiki Writing

Write, edit, and check MediaWiki 1.37 wikitext for **openSUSE Wiki** (`en.opensuse.org` and sister language wikis). Rules here match the live MediaWiki 1.37.6 setup, Chameleon (Bootstrap 4.1) skin, installed extensions, `Help:Style`, `openSUSE:Guiding principles`, and `Code of Conduct`.

## Workflow

1. **Pick the namespace, title, and distro scope.**
   Decide which namespace fits (`Main`, `SDB:`, `Portal:`, `HCL:`, `openSUSE:`, `Archive:`, `Book:`, `Help:`, `Category:`, `File:`, `User:`). Keep titles short, sentence-case, and free of CamelCase or extra colons. Note which distributions apply (`Tumbleweed`, `Slowroll`, `Leap 15.6`, `Leap 16.0`, `MicroOS`, `Aeon`, `Kalpa`) and whether the steps use mutable `zypper` or immutable `transactional-update`.

2. **Check the live wiki first (read-only).**
   Query `en.opensuse.org/api.php` (or `--lang <code>`) with [`scripts/wiki_lookup.py`](scripts/wiki_lookup.py) so you don't duplicate existing articles, invent missing templates, or add red-linked categories:
   - `python3 scripts/wiki_lookup.py search "<topic>"` to find existing pages and `SDB:` guides.
   - `python3 scripts/wiki_lookup.py page "<Title>"` to read the current revision before editing.
   - `python3 scripts/wiki_lookup.py template "<Name>"` to check that a template exists before using it.
   - `python3 scripts/wiki_lookup.py categories "<prefix>"` to pick real `[[Category:...]]` names.

3. **Pull in only the references you need:**
   - MediaWiki 1.37 markup and installed vs. absent extensions (`SyntaxHighlight`, `ParserFunctions`, `CategoryTree`, `DynamicPageList`, `GitHub`; no `Cite`/`<ref>`, no `Scribunto`/Lua, no `Translate`): [`references/wikitext-syntax.md`](references/wikitext-syntax.md)
   - `Help:Style`, `Code of Conduct`, `openSUSE:Guiding principles`, and anti-AI-slop prose rules: [`references/style-and-conduct.md`](references/style-and-conduct.md)
   - Namespace map and verified boilerplates (`Template:Article`, `Template:SDB article`, `Template:Portal`, `Template:Application`): [`references/namespaces-and-page-types.md`](references/namespaces-and-page-types.md)
   - Current openSUSE distros and CLI tooling (`zypper`, `transactional-update`, `opi`, OBS, Agama, YaST, Flatpak): [`references/distro-and-tooling.md`](references/distro-and-tooling.md)
   - Specialized sibling skills when a task belongs squarely to one area: `opensuse-wiki-templates`, `opensuse-wiki-translation`, `opensuse-wiki-sdb`, `opensuse-wiki-portals`, `opensuse-wiki-hcl`, `opensuse-wiki-applications`, `opensuse-wiki-categories`, `opensuse-wiki-maintenance`, `opensuse-wiki-media-and-embeds`.

4. **Draft clean, human-sounding wikitext.**
   - Start headings at level 2 (`== Heading ==`) and place `----` before each subsequent level-2 heading.
   - Add `{{Lowercase title}}` at the top if a main-namespace page title starts with `openSUSE`.
   - Write plain, direct third-person technical prose (no personal pronouns `I` / `We`, no promotional puffery, no AI filler, no fabricated URLs or Bugzilla numbers).
   - Keep commands safe for copy-paste: use `<username>` and `/dev/sdX` (never `/dev/sda`). Wrap shell snippets with `{{Usershell}}`, `{{Rootshell}}`, `{{Zypper}}`, or `<syntaxhighlight lang="bash">`, escaping literal `|` inside template parameters as `{{!}}` and using `command=` when `=` appears.
   - Put sources in inline external links `[https://... Label]` or under `== External links ==`. Never emit `<ref>`, `<references/>`, `{{cite web}}`, or `{{reflist}}`.
   - Put verified `[[Category:...]]` lines at the bottom (one per line), followed by interwiki links if applicable.

5. **Lint and run the pre-publish check.**
   Run `python3 scripts/wiki_lookup.py lint <draft.wiki> --verify-templates` on local drafts and clear every error and warning. Before returning the draft, verify all six gates:
   - [ ] Headings start at `==`, `----` separates level-2 sections, no links inside headings, no `About`/`Introduction` first heading, exact `openSUSE` spelling.
   - [ ] Prose reads like a human technical doc: zero AI puffery, zero staged `not just X, but also Y` phrasing, zero chatbot wrappers, and zero invented package names or bug IDs.
   - [ ] Neutral, respectful tone per `Code of Conduct`; root commands use safe placeholders (`sdX`, `<username>`) with `{{Warning}}` before destructive steps.
   - [ ] Every `{{Template}}` exists on `en.opensuse.org`; no Wikipedia-only templates or absent extension tags (`<ref>`, `<translate>`, `{{#invoke:}}`).
   - [ ] At least one verified `[[Category:...]]` appears at the bottom (one per line).
   - [ ] A concise MediaWiki edit summary accompanies the draft.

## What to Return

1. Target namespace and exact recommended page title.
2. Complete wikitext in a fenced `wikitext` block ready to paste into the editor.
3. Suggested categories (marking which ones were verified via `en.opensuse.org/api.php`).
4. One-line MediaWiki edit summary.
5. Short verification notes for any open TODOs, unverified templates, or distro caveats.
