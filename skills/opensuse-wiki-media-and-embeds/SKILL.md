---
name: opensuse-wiki-media-and-embeds
description: Embed images, Tango icons, openSUSE brand colors, GitHub files ({{#github}}), InputBoxes, RSS feeds, and videos (<videoflash>) on openSUSE Wiki (en.opensuse.org), and comply with openSUSE:Copyrights (GFDL 1.2). Use when adding screenshots, icons, color tables, GitHub README transclusions, search/create InputBoxes, RSS news widgets, or video embeds.
---

# openSUSE Wiki Media, Icons, Colors & Embeds

Handle images, icons, brand colors, copyright attribution, and extension embeds on `en.opensuse.org` following `Help:Icon`, `Help:Colors`, `Help:Content elements`, `Help:GitHub inclusion`, `Help:InputBox`, `Help:RSS feeds`, `Help:Video`, and `Terms of site` (`openSUSE:Copyrights`).

## Steps

1. **Verify the file or embed syntax first.**
   Check [`references/media-icons-and-embeds.md`](references/media-icons-and-embeds.md) for verified syntax on `en.opensuse.org`. Before embedding an image or icon, check that the `File:` page exists so you never introduce broken red file links:
   `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "File:<Filename>"`

2. **Follow openSUSE visual and copyright rules.**
   - **Image formats** (`Help:Style`): PNG for diagrams, icons, and flat UI screenshots; JPEG for photos; animated GIF for animations.
   - **Copyright (`Terms of site` / `openSUSE:Copyrights`)**: Non-software wiki content is published under **GNU Free Documentation License 1.2 (GFDL 1.2)** unless stated otherwise. Upload only images you created, public-domain assets, or media licensed for `openSUSE.org`, and record author full name, date, origin, and license on the `File:` page (never "created by me").
   - **Icons (`Help:Icon`)**: Reuse standard Tango `Icon-*.png` files at `32px` with `|link=` (`[[File:Icon-info.png|32px|link=]]`).
   - **No deprecated HTML**: Use `<div class="center">` instead of `<center>`, and prefer Chameleon Bootstrap 4.1 classes or `Help:Colors` hex codes (`#73ba25`, `#173f4f`, `#35b9ab`).
   - Return valid embed/image markup, attribution notes for any new upload, and a one-line MediaWiki edit summary.
