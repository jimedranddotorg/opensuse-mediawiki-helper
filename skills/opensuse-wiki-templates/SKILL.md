---
name: opensuse-wiki-templates
description: Select, invoke, maintain, and author MediaWiki templates for openSUSE Wiki (en.opensuse.org). Use when choosing openSUSE callout boxes, shell/command templates, maintenance tags, navbars, app/portal cards, verifying template parameters against Template:* pages, or creating a new openSUSE template and its mandatory /doc subpage.
---

# openSUSE Wiki Templates

Select verified **openSUSE Wiki** templates and author or maintain `Template:*` pages in full compliance with `Help:Template`, `Help:Standard templates`, `Help:Icon`, and `Help:Colors` on `en.opensuse.org` (MediaWiki 1.37.6 + Chameleon Bootstrap 4.1 + `ParserFunctions`, no Scribunto/Lua).

## Workflow & Completion Criteria

Follow these steps in order:

1. **Reuse an existing verified template first**:
   - `Help:Template` carries an explicit warning: **do not create a new template** when an existing template (or a simple category / `== See also ==` list) solves the need. The primary legitimate reason to create a new template is a new navigation bar (`Category:Navigational bars`) or a proven recurring multi-page pattern.
   - Consult [`references/standard-templates.md`](references/standard-templates.md) for the live-verified catalog of callouts, shell boxes, maintenance banners, application/portal cards, resource links, and navbars.
   - Verify any template not listed in the catalog before transcluding it via `en.opensuse.org/api.php` (or `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py template <Name>`).
   - *Completion criterion*: Either a verified existing template is selected with exact parameter names, or the need for a new `Template:*` page is explicitly justified.

2. **Invoke templates safely (wikitext pitfalls)**:
   - Escape any literal pipe (`|`) inside a template parameter value as `{{!}}` (especially common in `{{Usershell}}` / `{{Rootshell}}` shell pipelines).
   - Use named parameters (e.g., `command=...`, `1=...`) whenever a parameter value contains `=` (such as `dd if=... of=/dev/sdX` or `KEY=VALUE`).
   - Never transclude Wikipedia-only templates (`{{cite web}}`, `{{reflist}}`, `{{infobox ...}}`, `{{main}}`, `{{see also}}`, `{{cn}}`) — they do not exist on `en.opensuse.org`.
   - *Completion criterion*: Every template invocation uses verified parameter names and properly escapes `|` and `=`.

3. **Author or modify a `Template:*` page (only when justified)**:
   - Read [`references/authoring-and-doc.md`](references/authoring-and-doc.md) before writing template source.
   - Enforce `Help:Template` layout rules:
     - Title starts with `Template:`, sentence case, spaces instead of CamelCase.
     - Standard icons from `Help:Icon` (Tango set) sized at `32px` (or `48px`/`64px` only for large boxes; set `style="width:32px"` in table cells).
     - `width:100%` container width (or verify text flow for floating cards like `{{AppCard}}`) and **left-aligned** body text.
     - Use `ParserFunctions` (`{{#if:}}`, `{{#ifeq:}}`, `{{#switch:}}`) and Bootstrap 4.1 Chameleon classes (`alert`, `card`, `row`, `col-md-*`, `table`) — never Scribunto `{{#invoke:}}` or `<templatestyles>`.
     - Wrap transcluded markup cleanly in `<onlyinclude>...</onlyinclude>` or separate metadata with `<noinclude>...</noinclude>`.
   - *Completion criterion*: Template source follows `Help:Template` styling, uses only installed extensions, and isolates documentation/categories inside `<noinclude>`.

4. **Author the mandatory `/doc` subpage**:
   - Every openSUSE Wiki template **must** have a companion `Template:<Name>/doc` subpage transcluded inside `<noinclude>{{{{PAGENAME}}/doc}}</noinclude>` (or `{{{{FULLPAGENAME}}/doc}}` for boilerplate templates).
   - Include `Code:`, `Description:`, `Where:`, `Related templates:` (plus `Parameters` and `Examples` for parameterized templates), and categorize the `/doc` subpage in `<noinclude>[[Category:Template documentation]]</noinclude>`.
   - *Completion criterion*: Both `Template:<Name>` and `Template:<Name>/doc` are provided with matching categories and a concise MediaWiki edit summary.
