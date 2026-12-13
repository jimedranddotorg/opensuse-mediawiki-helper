---
name: opensuse-wiki-media-and-embeds
description: Embed images, Tango icons, openSUSE brand colors, GitHub files ({{#github}}), InputBoxes, RSS feeds, and videos (<videoflash>) on openSUSE Wiki (en.opensuse.org), and comply with openSUSE:Copyrights (GFDL 1.2). Use when adding screenshots, icons, color tables, GitHub README transclusions, search/create InputBoxes, RSS news widgets, or video embeds.
---

# openSUSE Wiki Media, Icons, Colors & Embeds

Handle visual assets, brand styling, copyright attribution, and rich MediaWiki extension embeds on `en.opensuse.org` following `Help:Icon`, `Help:Colors`, `Help:Content elements`, `Help:GitHub inclusion`, `Help:InputBox`, `Help:RSS feeds`, `Help:Video`, and `Terms of site` (`openSUSE:Copyrights`).

## Workflow & Completion Criteria

Follow these steps in order:

1. **Choose the right asset or embed mechanism**:
   - Consult [`references/media-icons-and-embeds.md`](references/media-icons-and-embeds.md) for verified extension syntax and asset conventions.
   - Verify whether a `File:` already exists on `en.opensuse.org` before embedding it (never emit broken red `[[File:...]]` links):
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "File:<Filename>"`
   - *Completion criterion*: Exact embed syntax or existing `File:` name verified.

2. **Enforce openSUSE visual & copyright rules**:
   - **Image formats** (`Help:Style`): PNG for diagrams/icons/flat UI screenshots, JPEG for photos, animated GIF for animations.
   - **Copyright (`Terms of site` / `openSUSE:Copyrights`)**: Wiki content is published under **GNU Free Documentation License 1.2 (GFDL 1.2)** unless stated otherwise. Only upload images you created, that are public domain, or explicitly licensed for `openSUSE.org`, and record author full name + creation date + origin on the `File:` description page (never "created by me").
   - **Icons (`Help:Icon`)**: Reuse the standard Tango `Icon-*.png` files at `32px` with `|link=` (`[[File:Icon-info.png|32px|link=]]`).
   - **No deprecated HTML**: Use `<div class="center">` instead of `<center>`, and prefer Chameleon Bootstrap 4.1 classes or `Help:Colors` hex values (`#73ba25`, `#173f4f`, `#35b9ab`).
   - *Completion criterion*: Valid embed/image markup, proper copyright/attribution note for new uploads, and concise edit summary.
