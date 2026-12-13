# Verified openSUSE Wiki Standard Templates

Every template below was checked live against `en.opensuse.org/api.php` (`Help:Standard templates`, `Help:Style`, `Help:Maintenance`, and individual `Template:*` / `/doc` pages).

## Hints, Callouts & Alerts

| Template | Verified Syntax | Purpose & Placement |
| :--- | :--- | :--- |
| **`Info`** | `{{Info\|Info text}}` | Supplementary notes. Anywhere. |
| **`Warning`** | `{{Warning\|Warning note}}` | Cautions and root/destructive command warnings. Anywhere. |
| **`Forbidden`** | `{{Forbidden\|Forbidden action}}` | Explicitly disallowed or dangerous actions. Anywhere. |
| **`Alert`** | `{{Alert\|info\|Text}}` *(themes: `info`, `success`, `warning`, `danger`; optional `class=`, `style=`)* | Bootstrap 4.1 alert block with `overflow: auto` to clear floating cards/images. |
| **`Box`** | `{{Box\|...}}` | Framed content box. Anywhere. |

## Article Intros, Version & Knowledge Boxes

| Template | Verified Syntax | Purpose & Placement |
| :--- | :--- | :--- |
| **`Intro`** | `{{Intro\|Short article summary}}` | Brief lead summary at the top of an article. |
| **`Special info`** | `{{Special info\|Info text}}` | TOC-styled intro box at the very top when `__NOTOC__` is set (avoid mixing with an active TOC). |
| **`Point here`** | `{{Point here\|[[Image:Icon-template.png\|48px\|link=]]\|Text}}` | Highlighted icon and callout block (escape `=` inside URLs as `%3D`). |
| **`Infobox`** | `{{Infobox}}` | Standard openSUSE sidebar infobox. |
| **`Knowledge`** | `{{Knowledge\|* Tested versions \|* Recommended articles \|* Related articles}}` | Three-column card below the intro listing tested openSUSE versions, prerequisites, and related reading. |
| **`Version note`** | `{{Version note\|Leap 15.6\|Description}}` | Version-compatibility callout below intro or TOC. |
| **`Lowercase title`** | `{{Lowercase title}}` | Renders page titles starting with `openSUSE` in lowercase (wraps `DISPLAYTITLE` with `lcfirst`). |

## Shell Commands & Package Installation

> **Escaping rule** (from `Template:Usershell/doc` and `Template:Rootshell/doc`): Replace any literal pipe `|` inside a command or output with `{{!}}`. Use named `command=` / `output=` parameters whenever the text contains `=`.

| Template | Verified Syntax | Purpose |
| :--- | :--- | :--- |
| **`Usershell`** | `{{Usershell\|command=zypper se vim\|output=...}}` *(or positional `{{Usershell\|cmd\|out}}`)* | Non-root (`user $`) syntax-highlighted bash command with optional output block. |
| **`Rootshell`** | `{{Rootshell\|command=dd if=image.iso of=/dev/sdX\|output=...}}` | Root (`root #`) syntax-highlighted bash command with optional output block. |
| **`Shell`** | `{{Shell\|# command or terminal session}}` | Generic `<div class="pre">` shell/output block. |
| **`Zypper`** | `{{Zypper\|pkg1 pkg2}}` *(defaults to lowercase page title if omitted)* | Renders `{{Usershell\|sudo zypper install ...}}`. |
| **`AppStream`** | `{{AppStream\|org.kde.kdenlive}}` | AppStream install button (ID from `/usr/share/metainfo/*.appdata.xml`). |
| **`OCI`** | `{{OCI\|https://software.opensuse.org/.../pkg.ymp}}` | 1-Click Install link for verified `.ymp` files. Pair with a `zypper` CLI alternative. |

## Cards & Application / Portal Layouts

| Template | Verified Syntax | Purpose |
| :--- | :--- | :--- |
| **`Card`** | `{{Card\|header=...\|body=...\|footer=...\|class=...\|style=...\|list=...}}` | Bootstrap 4.1 card container used in Portals and layouts. |
| **`AppCard`** | `{{AppCard\|name=...\|package=...\|icon=...\|screenshot=...\|description=...\|developer=...\|license=...}}` | Right-floated Bootstrap application summary card (used by `Template:Application`). |
| **`Edit button`** | `{{Edit button\|{{FULLPAGENAME}}/Intro}}` | Inline edit link for transcluded portal subpages. |
| **`Random portal component`** | `{{Random portal component\|max=5\|header=...\|footer=...\|subpage=Screenshots}}` | Rotates numbered portal subpages (used by `Template:Portal`). |

## Navigation, Resources & Interwiki

| Template | Verified Syntax | Purpose |
| :--- | :--- | :--- |
| **`Navbar`** | `{{Navbar\|TITLE=[[Main Page]]\|CONTENT=[[Page1]] - [[Page2]]}}` | Horizontal navigation bar linking sibling articles. |
| **`SDB navbar`** | `{{SDB navbar}}` | Support Database top navigation bar. |
| **`Wiki editing navbar`** | `{{Wiki editing navbar}}` | Navigation bar for `Help:` editing guides. |
| **`Wiki maintenance navbar`** | `{{Wiki maintenance navbar}}` | Navigation bar for wiki maintenance pages. |
| **`IW`** | `{{IW}}` or `{{IW\|Exact page name}}` | Adds interwiki links across localized openSUSE wikis **only when every linked wiki uses the exact same title**. Place at the bottom of the page. |
| **`Bug`** | `{{Bug\|123456}}` | Links to openSUSE Bugzilla (`bugzilla.opensuse.org`). |
| **`AI`** | `{{AI\|123456}}` | Links to an Action Item in openSUSE Bugzilla. |
| **`Feature`** | `{{Feature\|number}}` | Links to an openSUSE feature tracker entry. |
| **`Mailinglist`** | `{{Mailinglist\|users\|Description of mailing list}}` | Standardized openSUSE mailing list link. |
| **`User`** | `{{User\|Username}}` | Links to `User:`, `User talk:`, and `Special:Contributions/` (for team lists). |

## Maintenance & Lifecycle Banners (`Help:Maintenance`)

Place maintenance banners at the **top of the page** (or section for `Obsolete`); they automatically add the corresponding maintenance category:

| Template | Verified Syntax | Auto-Category / Purpose |
| :--- | :--- | :--- |
| **`Cleanup`** | `{{Cleanup}}` or `{{Cleanup\|Reason}}` | Article violates wiki guidelines and needs cleanup. |
| **`Expand`** | `{{Expand}}` | Stub article needing expansion (`Category:Pages that need expanding`). |
| **`Update`** | `{{Update\|Leap 16.0}}` | Article needs testing or updating for a newer openSUSE release. |
| **`Obsolete`** | `{{Obsolete}}` or `{{Obsolete\|15.4}}` | Outdated article or section (`Category:Pages that are obsolete`). |
| **`Merge`** | `{{Merge\|Target article}}` | Propose merging duplicate articles. |
| **`Delete`** | `{{Delete\|Reason}}` | Mark page for deletion review. |

## Official Page Boilerplates (for `MultiBoilerplate` or `{{subst:...}}`)

- `Template:Article`: main-namespace article skeleton
- `Template:SDB article`: Support Database (`SDB:`) skeleton
- `Template:Portal`: Bootstrap two-column portal skeleton (use `{{subst:Template:Portal}}`)
- `Template:Application`: software/application article skeleton (`AppCard`, `AppStream`, `Zypper`)
