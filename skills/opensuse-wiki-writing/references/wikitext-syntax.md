# openSUSE Wiki Wikitext Syntax & Installed Extensions

Self-contained reference for **MediaWiki 1.37.6** running the **Chameleon** (Bootstrap 4.1) skin on `en.opensuse.org`.

## Core Wikitext Markup

### Headings & Horizontal Rules
- Start section headings at level 2 (`==`). Level 1 (`=`) duplicates the article title and is forbidden by `Help:Style`.
- Put `----` on its own line before each subsequent level-2 section heading to separate major sections cleanly.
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
- Escape wiki markup literally: `<nowiki>{{Info|example}}</nowiki>`
- Invisible editorial comments (never visible to readers): `<!-- Editorial note for wiki editors -->`

### Lists & Definitions
- Bullet list: `* item` (`** nested`)
- Numbered list: `# step` (`## sub-step`)
- Definition list:
  ```wikitext
  ; Term
  : Definition text
  ```
- Indented continuation line inside a list item uses `:` or keeps block elements cleanly aligned without breaking numbering.

### Links
- Internal link: `[[Page title]]` or piped `[[Page title|Display label]]`
- Section link: `[[Help:Style#Headings|heading rules]]`
- Namespace link: `[[SDB:NVIDIA drivers|NVIDIA drivers]]`, `[[Portal:Tumbleweed|Tumbleweed Portal]]`
- Link to a category *without* adding the current page to it (leading colon!): `[[:Category:SDB:HOWTOs|HOWTOs]]`
- Link to a file page without embedding: `[[:File:Example.png]]`
- External link: `[https://doc.opensuse.org/ openSUSE Documentation]` (single brackets, space separating URL and label)
- Interwiki link to Wikipedia (inline): `[[wikipedia:Btrfs|Btrfs]]`
- Redirect page (must be on line 1): `#REDIRECT [[Target Page]]`

### Tables
Standard MediaWiki `wikitable` or Bootstrap 4.1 classes provided by the Chameleon skin (`table table-striped table-bordered`):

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

Bootstrap-styled table (used on `Help:Colors` and modern openSUSE pages):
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
- Embed image: `[[File:Screenshot.png|thumb|right|300px|Caption text]]`
- Centered full image: `[[File:Diagram.png|center]]`
- Decorative icon (unclickable): `[[File:Icon-info.png|32px|link=]]`
- Image format rules (`Help:Style`): PNG for diagrams/icons/flat-color graphics, JPEG for photos, animated GIF for animations.
- Note: Old revisions of articles display the *latest* version of an embedded file unless the filename changes.

### Magic Words & Behavior Switches
- `__TOC__` — place Table of Contents at a specific location (common after `{{Intro}}` / `{{Knowledge}}`).
- `__NOTOC__` — suppress TOC (common on Portals and pages using `{{Special info}}`).
- `__NOEDITSECTION__` — hide section `[edit]` links (used on `Portal:` pages).
- `__NOTITLE__` — provided by the installed `No title` extension to hide the default page title.
- `{{DISPLAYTITLE:...}}` — override display title (prefer `{{Lowercase title}}` for `openSUSE...` titles).
- `{{PAGENAME}}`, `{{FULLPAGENAME}}`, `{{NAMESPACE}}`, `{{TALKPAGENAME}}` — current page context variables.

### Categories & Sort Keys
Place at the very bottom of the article, one category per line:
```wikitext
[[Category:SDB:Networking]]
[[Category:Distribution]]
```
Optional sort key (e.g., on portals): `[[Category:Portals|{{PAGENAME}}]]`

---

## Verified Installed Extensions on `en.opensuse.org`

Verified against `en.opensuse.org/api.php?action=query&meta=siteinfo&siprop=extensions`:

| Extension | Usage on openSUSE Wiki |
| :--- | :--- |
| **SyntaxHighlight** | `<syntaxhighlight lang="bash">...</syntaxhighlight>`, `<syntaxhighlight lang="ini">...</syntaxhighlight>`, `<syntaxhighlight lang="xml">...</syntaxhighlight>`, inline `inline` attribute. Preferred for multi-line config files and code blocks. |
| **ParserFunctions** | `{{#if:}}`, `{{#ifeq:}}`, `{{#switch:}}`, `{{#expr:}}`, `{{#time:}}`. Primary logic engine for templates. |
| **Chameleon** (Bootstrap 4.1) | Enables Bootstrap 4.1 grid/cards/alerts (`<div class="row">`, `<div class="col-md-8">`, `class="table table-striped"`, `{{Card}}`, `{{Alert}}`). |
| **CategoryTree** | `<categorytree>SDB</categorytree>` to render interactive category hierarchies. |
| **DynamicPageList** | `<DynamicPageList>` for auto-updated category-based article lists. |
| **GitHub** | `{{#github:README.md|openSUSE/geekodoc|develop}}` to transclude files from GitHub repositories (`Help:GitHub inclusion`). |
| **InputBox** | `<inputbox>type=search</inputbox>` or `type=create` (`Help:InputBox`). |
| **MultiBoilerplate** | Editor dropdown for loading standard boilerplates (`Template:Article`, `Template:SDB article`, `Template:Portal`, `Template:Application`). |
| **No title** | `__NOTITLE__` magic word to hide page title header. |
| **Interwiki** | Cross-wiki linking across openSUSE language subdomains and external wikis. |
| **RSS feed** | `<rss>...</rss>` for portal news feeds (`Help:RSS feeds`). |
| **VideoFlash** | Embedding supported video players (`Help:Video`). |

## Extensions Explicitly ABSENT on `en.opensuse.org`

Do **not** use syntax from these extensions — they are not installed on `en.opensuse.org` and will render broken raw markup:

| Absent Extension | Broken Syntax to Avoid | openSUSE Wiki Alternative |
| :--- | :--- | :--- |
| **Cite** | `<ref>...</ref>`, `<references/>`, `{{reflist}}`, `{{cite web}}`, `{{cite book}}` | Use inline external links `[https://example.org Source title]` or list references under `== External links ==` / `== See also ==`. |
| **Scribunto** | `{{#invoke:...}}`, `Module:*` Lua modules | Use `ParserFunctions` (`{{#if:}}`, `{{#switch:}}`) in wikitext templates. |
| **Translate** | `<translate>`, `<languages/>`, `<!--T:1-->` | Use separate language subdomains (`de.opensuse.org`, `es.opensuse.org`, etc.) and interwiki links (`{{IW}}` or `[[de:...]]`). |
| **TemplateStyles** | `<templatestyles src="..."/>` | Use Bootstrap 4.1 classes (Chameleon) or minimal inline `style="..."` per `Help:Template`. |
| **VisualEditor** | VisualEditor-only TemplateData assumptions | Write clean, human-readable wikitext; document templates on `Template:Name/doc`. |
