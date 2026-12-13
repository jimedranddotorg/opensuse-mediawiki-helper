# openSUSE Wiki Wikitext Syntax & Installed Extensions

Self-contained reference for **MediaWiki 1.37.6** running the **Chameleon** (Bootstrap 4.1) skin on `en.opensuse.org`.

## Core Wikitext Markup

### Headings & Horizontal Rules
- Start section headings at level 2 (`==`). Level 1 (`=`) duplicates the page title and is disallowed by `Help:Style`.
- Place `----` on its own line before each subsequent level-2 heading to separate major sections.
- Never place links (`[[...]]`) inside headings; link the term on first mention in the section body.

```wikitext
== Installation ==
=== Tumbleweed ===
=== Leap ===

----

== Configuration ==
```

### Text Formatting & Inline Code
- Bold: `'''bold'''` | Italic: `''italic''` | Bold italic: `'''''bold italic'''''`
- Inline paths, keys, filenames, packages: `<code>/etc/zypp/zypp.conf</code>`, `<code>F5</code>`, `<code>Tab</code>`
- Literal wiki markup: `<nowiki>{{Info|example}}</nowiki>`
- Invisible editorial comments: `<!-- Note for wiki editors -->`

### Lists & Definitions
- Bullet list: `* item` (`** nested`)
- Numbered list: `# step` (`## sub-step`)
- Definition list:
  ```wikitext
  ; Term
  : Definition text
  ```

### Links
- Internal link: `[[Page title]]` or piped `[[Page title|Display label]]`
- Section link: `[[Help:Style#Headings|heading rules]]`
- Namespace link: `[[SDB:NVIDIA drivers|NVIDIA drivers]]`, `[[Portal:Tumbleweed|Tumbleweed Portal]]`
- Category link without adding the current page to that category (leading colon): `[[:Category:SDB:HOWTOs|HOWTOs]]`
- File page link without embedding: `[[:File:Example.png]]`
- External link: `[https://doc.opensuse.org/ openSUSE Documentation]`
- Wikipedia interwiki link: `[[wikipedia:Btrfs|Btrfs]]`
- Redirect (line 1 only): `#REDIRECT [[Target Page]]`

### Tables
Standard MediaWiki `wikitable` or Bootstrap 4.1 classes provided by Chameleon (`table table-striped table-bordered`):

```wikitext
{| class="wikitable"
|-
! Column 1 !! Column 2 !! Column 3
|-
| Row 1 A || Row 1 B || Row 1 C
|-
| Row 2 A || Row 2 B || Row 2 C
|}
```

Bootstrap-styled table (used on `Help:Colors` and newer openSUSE pages):
```wikitext
{| class="table table-striped table-bordered"
|- class="thead-light"
! Distro !! Update Tool !! Lifecycle
|-
| Tumbleweed || <code>zypper dup</code> || Rolling
|-
| MicroOS / Aeon || <code>transactional-update</code> || Atomic rolling
|}
```

### Files & Images
- Thumbnail: `[[File:Screenshot.png|thumb|right|300px|Caption text]]`
- Centered diagram: `[[File:Diagram.png|center]]`
- Decorative unclickable icon: `[[File:Icon-info.png|32px|link=]]`
- Formats (`Help:Style`): PNG for diagrams/icons/flat-color graphics, JPEG for photos, animated GIF for animations.
- Old article revisions still display the latest version of an embedded file unless the filename changes.

### Magic Words & Behavior Switches
- `__TOC__`: place the Table of Contents at a specific position (often after `{{Intro}}` / `{{Knowledge}}`).
- `__NOTOC__`: hide the TOC (used on Portals and pages with `{{Special info}}`).
- `__NOEDITSECTION__`: hide section `[edit]` links (used on `Portal:` pages).
- `__NOTITLE__`: provided by the `No title` extension to hide the default page title.
- `{{DISPLAYTITLE:...}}`: override display title (use `{{Lowercase title}}` for `openSUSE...` titles).
- `{{PAGENAME}}`, `{{FULLPAGENAME}}`, `{{NAMESPACE}}`, `{{TALKPAGENAME}}`: page context variables.

### Categories & Sort Keys
Put categories at the bottom of the page, one per line:
```wikitext
[[Category:SDB:Networking]]
[[Category:Distribution]]
```
Optional sort key (common on portals): `[[Category:Portals|{{PAGENAME}}]]`

---

## Verified Installed Extensions on `en.opensuse.org`

Checked via `en.opensuse.org/api.php?action=query&meta=siteinfo&siprop=extensions`:

| Extension | Usage on openSUSE Wiki |
| :--- | :--- |
| **SyntaxHighlight** | `<syntaxhighlight lang="bash">...</syntaxhighlight>`, `ini`, `xml`, or `inline` attribute. Preferred for multi-line config files and scripts. |
| **ParserFunctions** | `{{#if:}}`, `{{#ifeq:}}`, `{{#switch:}}`, `{{#expr:}}`, `{{#time:}}`. Primary template logic engine. |
| **Chameleon** (Bootstrap 4.1) | Bootstrap 4.1 grid, cards, tables, and alerts (`<div class="row">`, `<div class="col-md-8">`, `table table-striped`, `{{Card}}`, `{{Alert}}`). |
| **CategoryTree** | `<categorytree>SDB</categorytree>` for expandable category trees. |
| **DynamicPageList** | `<DynamicPageList>` for auto-updated category listings. |
| **GitHub** | `{{#github:README.md|openSUSE/geekodoc|develop}}` to include files from GitHub repos (`Help:GitHub inclusion`). |
| **InputBox** | `<inputbox>type=search</inputbox>` or `type=create` (`Help:InputBox`). |
| **MultiBoilerplate** | Editor dropdown for loading `Template:Article`, `Template:SDB article`, `Template:Portal`, `Template:Application`. |
| **No title** | `__NOTITLE__` magic word to hide the page title header. |
| **Interwiki** | Cross-wiki linking across openSUSE language subdomains and external wikis. |
| **RSS feed** | `<rss>...</rss>` for portal news feeds (`Help:RSS feeds`). |
| **VideoFlash** | Embedding supported video players (`Help:Video`). |

## Extensions Explicitly ABSENT on `en.opensuse.org`

Avoid markup from these extensions; none of them are installed on `en.opensuse.org` and they render raw broken tags:

| Absent Extension | Broken Syntax to Avoid | openSUSE Wiki Alternative |
| :--- | :--- | :--- |
| **Cite** | `<ref>...</ref>`, `<references/>`, `{{reflist}}`, `{{cite web}}`, `{{cite book}}` | Inline external links `[https://example.org Source title]` or entries under `== External links ==` / `== See also ==`. |
| **Scribunto** | `{{#invoke:...}}`, `Module:*` Lua modules | `ParserFunctions` (`{{#if:}}`, `{{#switch:}}`) inside wikitext templates. |
| **Translate** | `<translate>`, `<languages/>`, `<!--T:1-->` | Separate language subdomains (`de.opensuse.org`, `es.opensuse.org`, etc.) linked with `{{IW}}` or `[[de:...]]`. |
| **TemplateStyles** | `<templatestyles src="..."/>` | Chameleon Bootstrap 4.1 classes or minimal inline `style="..."`. |
| **VisualEditor** | VisualEditor-only TemplateData assumptions | Plain wikitext documented on `Template:Name/doc`. |
