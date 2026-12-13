# openSUSE Wiki Media, Icons, Colors & Extension Embeds

Verified live against `Help:Icon`, `Help:Colors`, `Help:Content elements`, `Help:GitHub inclusion`, `Help:InputBox`, `Help:RSS feeds`, `Help:Video`, and `Terms of site` (`openSUSE:Copyrights`) on `en.opensuse.org`.

## Images & Copyright (`Help:Style` & `Terms of site`)

- **Formats**: PNG (icons, diagrams, flat-color UI graphics), JPEG (photographs), GIF (animations).
- **Markup**:
  - Thumbnail with caption: `[[File:Example-screenshot.png|thumb|right|300px|Short descriptive caption]]`
  - Centered diagram: `[[File:Wiki-architecture-namespaces-v4.png|center]]`
  - Unclickable decorative icon: `[[File:Icon-info.png|32px|link=]]`
- **Versioning caveat**: Historical article revisions still display the **latest** uploaded version of an image unless a new filename is used.
- **License & Attribution**: Non-software content on `en.opensuse.org` is licensed under **GFDL 1.2** unless otherwise noted. On every new `File:` description page, explicitly state origin, full creator name, date, and license (e.g., `Screenshot created by Jane Doe on 2026-12-14, GFDL 1.2`).

## Standard Tango Icons (`Help:Icon`)

Size standard icons at `32px` (or `48px`/`64px` only in large feature blocks) and include `|link=`:
- **Namespaces**: `File:Icon-community.png`, `File:Icon-distribution.png`, `File:Icon-wiki.png`
- **Actions**: `File:Icon-checked.png`, `File:Icon-cross.png`, `File:Icon-obsolete.png`, `File:Icon-cleanup.png`, `File:Icon-expand.png`, `File:Icon-merge.png`, `File:Icon-localize.png`
- **Hints**: `File:Icon-info.png`, `File:Icon-warning.png`, `File:Icon-forbidden.png`, `File:Icon-help.png`, `File:Icon-manual.png`

## Official openSUSE Brand Colors (`Help:Colors`)

| Name | Base Hex | Shades |
| :--- | :--- | :--- |
| **Green** | `#73ba25` | 90% `#81c13b`, 75% `#96cb5c`, 50% `#b9dc92`, 25% `#dceec8` |
| **Dark Blue** | `#173f4f` | 90% `#2f5361`, 75% `#516f7b`, 50% `#8b9fa7`, 25% `#c5cfd3` |
| **Cyan** | `#35b9ab` | Accent |

## Built-In Content Elements (`Help:Content elements`)

- Centered block (replaces deprecated `<center>`): `<div class="center">centered text</div>`
- Terminal-styled block: `<div class="shell">...</div>`
- Horizontally scrollable preformatted block (max height `25em`): `<div class="pre_hscroll">...</div>`
- Meeting minutes block (`Help:Style`): `<div class="minutes">...</div>`

## GitHub File Inclusion (`Help:GitHub inclusion`)

Transclude a file directly from a GitHub repository using the installed `GitHub` extension:

```wikitext
{{#github:README.md|openSUSE/geekodoc|develop}}
```
Format: `{{#github:<path/to/file>|<owner>/<repo>|<branch>}}`.

## InputBox (`Help:InputBox`)

Wrap inside a single-cell wiki table to left-align cleanly on openSUSE's installed InputBox version:

```wikitext
{|
|-
|<inputbox>
type=search
width=50
buttonlabel=Go
searchbuttonlabel=Search
namespaces=SDB**,Main
break=no
</inputbox>
|}
```

Create-page box example:
```wikitext
<inputbox>
type=create
prefix=SDB:
buttonlabel=Create SDB article
</inputbox>
```

## RSS Feeds (`Help:RSS feeds`)

```wikitext
<rss max="5" date="M d">https://planet.opensuse.org/global/rss20.xml</rss>
```
**Important**: `<rss>` does not follow HTTP redirects, so always pass the direct canonical feed URL.

## Video Embeds (`Help:Video`, `VideoFlash` Extension)

- **YouTube**: `<videoflash type="youtube">VideoID</videoflash>` (pass only the video ID from `?v=...`, not the full URL)
- **Vimeo**: `<videoflash type="vimeo">VideoID</videoflash>`
