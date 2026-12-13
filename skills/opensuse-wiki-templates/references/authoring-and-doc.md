# Authoring & Documenting openSUSE Wiki Templates

Distilled from live `Help:Template`, `Help:Icon`, `Help:Colors`, and verified `Template:*` / `Template:*/doc` pages on `en.opensuse.org`.

## When to Create vs. Reuse (`Help:Template`)

- **Default rule**: Reuse an existing template from `Help:Standard templates` or `Category:Templates`.
- **Acceptable new templates**: New navigation bars (`Category:Navigational bars` wrapping `{{Navbar|TITLE=...|CONTENT=...}}`) or a recurring multi-article UI element agreed with `openSUSE:Wiki team`.
- **Do not use templates for**: Link lists that belong in a `[[Category:...]]` or a `== See also ==` section, or hidden content-categorization side effects (only maintenance/stub banners should auto-categorize pages).

## Naming & Layout Standards (`Help:Template`)

- **Title**: Starts with `Template:`, sentence case (capitalize first letter only), spaces instead of CamelCase (`Template:Version note`, not `Template:VersionNote`).
- **Case sensitivity**: Template names are case-sensitive after the first letter.
- **Icon sizing**: Use **`32px`** for standard box/banner icons (`[[File:Icon-info.png|32px|link=]]`). Use `48px` or `64px` only on unusually large blocks. Inside tables, set `style="width:32px"` on the icon cell to keep column width tight.
- **Width**: Default to **`width:100%`** of page width unless designing a deliberate floating sidebar card (such as `{{AppCard}}`, which uses Bootstrap `float-md-right ml-md-3 w-md-30` and `max-width:350px`).
- **Alignment**: Keep body text **left-aligned** so readers' eyes find a consistent left edge on every line.
- **Bootstrap 4.1 (Chameleon) classes**: Prefer Chameleon/Bootstrap utility classes (`alert alert-info`, `card`, `card-header`, `card-body`, `row`, `col-md-4`, `d-flex`, `mb-3`, `px-3`, `table table-striped table-bordered`) over heavy custom inline CSS.

## Official openSUSE Brand Colors (`Help:Colors`)

| Color | Hex | Shades |
| :--- | :--- | :--- |
| **openSUSE Green** | `#73ba25` | 90% `#81c13b`, 75% `#96cb5c`, 50% `#b9dc92`, 25% `#dceec8` |
| **Dark Blue** | `#173f4f` | 90% `#2f5361`, 75% `#516f7b`, 50% `#8b9fa7`, 25% `#c5cfd3` |
| **Cyan** | `#35b9ab` | Accent highlight |

## Standard Tango Icons (`Help:Icon`)

Use the established Tango icon set rather than uploading duplicate custom icons:
- **Namespaces**: `Icon-community.png`, `Icon-distribution.png`, `Icon-wiki.png`
- **Actions / Maintenance**: `Icon-checked.png`, `Icon-cross.png`, `Icon-obsolete.png`, `Icon-cleanup.png`, `Icon-expand.png`, `Icon-merge.png`, `Icon-localize.png`
- **Hints**: `Icon-info.png`, `Icon-warning.png`, `Icon-forbidden.png`, `Icon-help.png`, `Icon-manual.png`

Always include `|link=` on decorative icons (`[[File:Icon-info.png|32px|link=]]`) so clicking the icon does not navigate away to the file page.

## Parser Logic (`ParserFunctions` Only — No Lua)

Because `Scribunto` is **not** installed on `en.opensuse.org`, implement conditional template logic with `ParserFunctions`:

```wikitext
<onlyinclude>{{Alert|1=info|2=<div style="display: flex; align-items: center; gap: 1rem">[[File:Icon-info.png|32px|link=]]<div>'''{{{title|Note}}}'''{{#if:{{{1|}}}|<br />{{{1}}}|}}</div></div>}}</onlyinclude>
<noinclude>
{{{{PAGENAME}}/doc}}
[[Category:Info box templates]]
</noinclude>
```

### Inclusion Tags
- `<onlyinclude>...</onlyinclude>` — cleanest pattern on openSUSE Wiki: only what sits inside is transcluded; everything outside (documentation, template categories, interwiki links) stays on the template page itself.
- `<noinclude>...</noinclude>` — visible on the `Template:` page only (use for `{{{{PAGENAME}}/doc}}`, `[[Category:Templates]]`, and template interwikis).
- `<includeonly>...</includeonly>` — active only on transcluding pages (use sparingly, e.g., maintenance categories in `{{Expand}}` / `{{Obsolete}}`).

## Mandatory `/doc` Subpage Format (`Help:Template`)

Every template **must** be documented on `Template:<Name>/doc`. Standard openSUSE format:

```wikitext
* '''Code:''' <code><nowiki>{{</nowiki>[[Template:Example|Example]]|Parameter text<nowiki>}}</nowiki></code>
* '''Description:''' Concise explanation of what the template renders and when to use it.
* '''Where:''' Top of the page / Anywhere / Bottom of the article
* '''Related templates:''' [[Template:Info|Info]], [[Template:Warning|Warning]]

== Parameters ==
* <code>{{{1}}}</code> — Primary message text (required).
* <code>{{{title}}}</code> — Optional heading text (default: <code>Note</code>).

== Examples ==
<pre>{{Example|Sample message}}</pre>
{{Example|Sample message}}

<noinclude>
[[Category:Template documentation]]
</noinclude>
```

## New Navbar Template Pattern

The most common legitimate new template is a topic navigation bar:

```wikitext
<onlyinclude>{{Navbar
|TITLE=[[Portal:Topic|Topic Portal]]
|CONTENT=[[Topic Overview|Overview]] - [[SDB:Topic troubleshooting|Troubleshooting]] - [[:Category:Topic|Category]]
}}</onlyinclude>
<noinclude>
{{{{PAGENAME}}/doc}}
[[Category:Navigational bars]]
</noinclude>
```
