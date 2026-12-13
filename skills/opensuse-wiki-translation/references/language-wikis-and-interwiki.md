# openSUSE Language Wikis & Interwiki Architecture

Verified live against `en.opensuse.org/api.php?action=query&meta=siteinfo&siprop=interwikimap`, `Help:Language wikis`, `Help:Translation`, and `Template:IW`.

## Architecture Overview

- openSUSE Wiki runs **independent MediaWiki instances per language subdomain** rather than a single multilingual wiki using the Wikimedia `Translate` extension.
- Coordination documentation lives at `languages.opensuse.org/Help:Translation` (referenced by `en.opensuse.org/Help:Translation`).
- Because each language wiki has its own database, **pages, templates, categories, and namespaces are separate** per subdomain (e.g., German uses `Vorlage:` / `Kategorie:` / `Hilfe:`, Italian uses `Aiuto:`, Russian uses `Справка:` / `Шаблон:`, Spanish uses `Ayuda:`).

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

> **Unregistered languages (e.g., `id` / Indonesian)**: Notice that `id` is **not** currently in `en.opensuse.org`'s `interwikimap`. Always verify with `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py interwikis` before emitting `[[<lang>:...]]` interwiki syntax — if a prefix is not registered on the source wiki, `[[id:Title]]` renders as a broken red internal link instead of a sidebar language link. For languages without an active subdomain or registered interwiki prefix, check `languages.opensuse.org` or link via standard external URL `[https://...]` if hosted elsewhere.

## Interwiki Link Conventions

### Manual Interwiki Links (Preferred when Titles Differ)
Place at the very bottom of the page, after all `[[Category:...]]` lines, sorted alphabetically by prefix:

```wikitext
[[Category:Wiki styling help]]

[[de:Hilfe:Stil]]
[[el:Help:Style]]
[[it:Aiuto:Stile]]
[[ru:Справка:Стиль]]
```

### Inline Cross-Wiki Links (Leading Colon)
To link to another language wiki *inside* prose without adding a sidebar language entry, prefix with a leading colon:
- `[[:en:Help:Style|English Style Guide]]`
- `[[:de:SDB:NVIDIA-Treiber|German SDB guide]]`

### `{{IW}}` Template (Identical Titles Only)
`en.opensuse.org` provides `{{IW}}` (and `{{IW|Page name}}`) to emit a bulk list of language interwiki links automatically.
- **Only use `{{IW}}`** when the exact same untranslated page title is used across localized wikis (common for brand/software names like `Firefox`, `Docker`, `SDB:Zypper`, or shared templates).
- **Never use `{{IW}}`** when localized wikis translate the title (e.g., `Help:Style` → `de:Hilfe:Stil`, `it:Aiuto:Stile`). Use explicit `[[lang:Localized Title]]` lines instead.
