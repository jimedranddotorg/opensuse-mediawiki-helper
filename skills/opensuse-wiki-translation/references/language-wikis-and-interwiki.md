# openSUSE Language Wikis & Interwiki Architecture

Verified live against `en.opensuse.org/api.php?action=query&meta=siteinfo&siprop=interwikimap`, `Help:Language wikis`, `Help:Translation`, and `Template:IW`.

## Architecture Overview

- openSUSE Wiki runs **separate MediaWiki instances per language subdomain** rather than a single multilingual wiki using the Wikimedia `Translate` extension.
- Coordination guidelines live at `languages.opensuse.org/Help:Translation` (linked from `en.opensuse.org/Help:Translation`).
- Each language subdomain has its own database, so **pages, templates, categories, and localized namespaces are independent** (for example, German uses `Vorlage:` / `Kategorie:` / `Hilfe:`, Italian uses `Aiuto:`, Russian uses `Справка:` / `Шаблон:`, Spanish uses `Ayuda:`).

## Verified openSUSE Interwiki Prefixes (`en.opensuse.org`)

Live prefixes pointing to `*.opensuse.org` in `en.opensuse.org`'s `interwikimap`:

| Prefix | Target Wiki | Language |
| :--- | :--- | :--- |
| `cn` | `cn.opensuse.org` | Chinese (alias) |
| `cs` / `cz` | `cs.opensuse.org` / `cz.opensuse.org` | Czech (Česky) |
| `de` | `de.opensuse.org` | German (Deutsch) |
| `el` | `el.opensuse.org` | Greek (Ελληνικά) |
| `en` | `en.opensuse.org` | English |
| `es` | `es.opensuse.org` | Spanish (Castellano) |
| `fi` | `fi.opensuse.org` | Finnish (Suomi) |
| `fr` | `fr.opensuse.org` | French (Français) |
| `hu` | `hu.opensuse.org` | Hungarian (Magyar) |
| `is` | `is.opensuse.org` | Icelandic (Íslenska) |
| `it` | `it.opensuse.org` | Italian (Italiano) |
| `ja` | `ja.opensuse.org` | Japanese (日本語) |
| `languages` | `languages.opensuse.org` | Wiki translation coordination |
| `nl` | `nl.opensuse.org` | Dutch (Nederlands) |
| `pl` | `pl.opensuse.org` | Polish (Polski) |
| `pt` | `pt.opensuse.org` | Portuguese (Português) |
| `ro` | `ro.opensuse.org` | Romanian (Română) |
| `ru` | `ru.opensuse.org` | Russian (Русский) |
| `sv` | `sv.opensuse.org` | Swedish (Svenska) |
| `tr` | `tr.opensuse.org` | Turkish (Türkçe) |
| `vi` | `vi.opensuse.org` | Vietnamese (Tiếng Việt) |
| `zh` | `zh.opensuse.org` | Chinese (Simplified/Traditional) |
| `zh-tw` | `zh-tw.opensuse.org` | Traditional Chinese (繁體中文) |

> **Unregistered languages (such as `id` / Indonesian)**: `id` is not currently in `en.opensuse.org`'s `interwikimap`. Check `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py interwikis` before writing `[[<lang>:...]]`; an unregistered prefix turns into a broken red internal link instead of a sidebar language link. For languages without a registered subdomain prefix, check `languages.opensuse.org` or link via an external URL `[https://...]`.

## Interwiki Link Conventions

### Manual Interwiki Links (Preferred when Titles Differ)
Put interwiki links at the bottom of the page after all `[[Category:...]]` lines, sorted alphabetically by prefix:

```wikitext
[[Category:Wiki styling help]]

[[de:Hilfe:Stil]]
[[el:Help:Style]]
[[it:Aiuto:Stile]]
[[ru:Справка:Стиль]]
```

### Inline Cross-Wiki Links (Leading Colon)
To link to another language wiki inside prose without creating a sidebar language link, add a leading colon:
- `[[:en:Help:Style|English Style Guide]]`
- `[[:de:SDB:NVIDIA-Treiber|German SDB guide]]`

### `{{IW}}` Template (Identical Titles Only)
`en.opensuse.org` provides `{{IW}}` (and `{{IW|Page name}}`) to generate a standard set of interwiki links automatically.
- Use `{{IW}}` only when every linked wiki keeps the exact same untranslated page title (common for software names like `Firefox`, `Docker`, `SDB:Zypper`, or shared templates).
- Do not use `{{IW}}` when titles are translated (`Help:Style` vs. `de:Hilfe:Stil` or `it:Aiuto:Stile`). Write explicit `[[lang:Localized Title]]` lines instead.
