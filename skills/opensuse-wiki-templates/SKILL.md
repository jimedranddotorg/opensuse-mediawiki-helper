---
name: opensuse-wiki-templates
description: Select, invoke, maintain, and author MediaWiki templates for openSUSE Wiki (en.opensuse.org). Use when choosing openSUSE callout boxes, shell/command templates, maintenance tags, navbars, app/portal cards, verifying template parameters against Template:* pages, or creating a new openSUSE template and its mandatory /doc subpage.
---

# openSUSE Wiki Templates

Pick verified **openSUSE Wiki** templates and author or maintain `Template:*` pages following `Help:Template`, `Help:Standard templates`, `Help:Icon`, and `Help:Colors` on `en.opensuse.org` (MediaWiki 1.37.6, Chameleon Bootstrap 4.1, and `ParserFunctions`; no Scribunto/Lua).

## Workflow

1. **Reuse an existing verified template first.**
   `Help:Template` warns against creating new templates whenever an existing template, a category, or a `== See also ==` list already does the job. New templates are normally limited to navigation bars (`Category:Navigational bars`) or recurring multi-page blocks agreed with `openSUSE:Wiki team`.
   - Look up verified callouts, shell boxes, maintenance banners, cards, resource links, and navbars in [`references/standard-templates.md`](references/standard-templates.md).
   - Before using any template outside that catalog, check that it exists on the live wiki:
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py template <Name>`

2. **Avoid wikitext parameter traps.**
   - Escape any literal pipe (`|`) inside a template parameter value as `{{!}}` (common in shell pipelines inside `{{Usershell}}` and `{{Rootshell}}`).
   - Use named parameters (`command=...`, `1=...`) whenever the value contains `=` (for example, `dd if=... of=/dev/sdX` or `KEY=VALUE`).
   - Do not use Wikipedia-only templates (`{{cite web}}`, `{{reflist}}`, `{{infobox ...}}`, `{{main}}`, `{{see also}}`, `{{cn}}`); none of them exist on `en.opensuse.org`.

3. **Author or update a `Template:*` page (only when justified).**
   Read [`references/authoring-and-doc.md`](references/authoring-and-doc.md) first, then follow `Help:Template` rules:
   - Prefix with `Template:`, use sentence case, and separate words with spaces instead of CamelCase.
   - Use standard Tango icons (`Help:Icon`) sized at `32px` (or `48px`/`64px` only on large blocks; set `style="width:32px"` on table cells) with `|link=`.
   - Default to `width:100%` (unless intentionally designing a floating card like `{{AppCard}}`) and keep body text left-aligned.
   - Write conditional logic with `ParserFunctions` (`{{#if:}}`, `{{#ifeq:}}`, `{{#switch:}}`) and style with Chameleon Bootstrap 4.1 classes (`alert`, `card`, `row`, `col-md-*`, `table`). Never use Scribunto `{{#invoke:}}` or `<templatestyles>`.
   - Wrap transcluded markup in `<onlyinclude>...</onlyinclude>` and keep documentation and template categories inside `<noinclude>...</noinclude>`.

4. **Include the mandatory `/doc` subpage.**
   Every template on `en.opensuse.org` needs a companion `Template:<Name>/doc` subpage transcluded inside `<noinclude>{{{{PAGENAME}}/doc}}</noinclude>` (or `{{{{FULLPAGENAME}}/doc}}` for boilerplates). Document `Code:`, `Description:`, `Where:`, `Related templates:`, parameters, and working examples, and categorize `/doc` inside `<noinclude>[[Category:Template documentation]]</noinclude>`. Return both pages with a short MediaWiki edit summary.
