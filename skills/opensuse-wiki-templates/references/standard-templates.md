# Verified openSUSE Wiki Standard Templates

Every template below was verified live against `en.opensuse.org/api.php` (`Help:Standard templates`, `Help:Style`, `Help:Maintenance`, and individual `Template:*` / `/doc` pages).

## Hints, Callouts & Alerts

| Template | Verified Syntax | Purpose & Placement |
| :--- | :--- | :--- |
| **`Info`** | `{{Info\|Info text}}` | Helpful supplementary information. Anywhere. |
| **`Warning`** | `{{Warning\|Warning note}}` | Cautions and root/destructive command warnings. Anywhere. |
| **`Forbidden`** | `{{Forbidden\|Forbidden action}}` | Explicitly disallowed or dangerous actions. Anywhere. |
| **`Alert`** | `{{Alert\|info\|Text}}` *(themes: `info`, `success`, `warning`, `danger`; optional `class=`, `style=`)* | Bootstrap 4.1 alert component with `overflow: auto` to clear floating cards/images. |
| **`Box`** | `{{Box\|...}}` | Framed content box. Anywhere. |

## Article Intros, Version & Knowledge Boxes

| Template | Verified Syntax | Purpose & Placement |
| :--- | :--- | :--- |
| **`Intro`** | `{{Intro\|Short article summary}}` | Concise lead summary at the top of an article. |
| **`Special info`** | `{{Special info\|Info text}}` | TOC-styled intro box used at the very top when `__NOTOC__` is set (avoid mixing with an active TOC). |
| **`Point here`** | `{{Point here\|[[Image:Icon-template.png\|48px\|link=]]\|Text}}` | Highlighted icon + callout block. |
| **`Infobox`** | `{{Infobox}}` | Standard openSUSE sidebar infobox. |
| **`Knowledge`** | `{{Knowledge\|* Tested versions \|* Recommended articles \|* Related articles}}` | Three-column card at top of an article (below intro) listing tested openSUSE versions, recommended prerequisites, and related reading. |
| **`Version note`** | `{{Version note\|Leap 15.6\|Description}}` | Version-compatibility callout below intro/TOC. |
| **`Lowercase title`** | `{{Lowercase title}}` | Renders page titles starting with `openSUSE` in lowercase (wraps `DISPLAYTITLE` with `lcfirst`). |

## Shell Commands & Package Installation

> **Important escaping rule** (from `Template:Usershell/doc` and `Template:Rootshell/doc`): Replace any literal pipe `|` inside a command or output with `{{!}}`. Always use named `command=` / `output=` parameters if the string contains `=`.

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
| **`Card`** | `{{Card\|header=...\|body=...\|footer=...\|class=...\|style=...\|list=...}}` | Bootstrap 4.1 card container used heavily in Portals and layouts. |
| **`AppCard`** | `{{AppCard\|name=...\|package=...\|icon=...\|screenshot=...\|description=...\|developer=...\|license=...}}` | Right-floated Bootstrap application summary card (used by `Template:Application`). |
| **`Edit button`** | `{{Edit button\|{{FULLPAGENAME}}/Intro}}` | Inline edit link for transcluded portal subpages. |
| **`Random portal component`** | `{{Random portal component\|max=5\|header=...\|footer=...\|subpage=Screenshots}}` | Rotates numbered portal subpages (used by `Template:Portal`). |

## Navigation, Resources & Interwiki

| Template | Verified Syntax | Purpose |
| :--- | :--- | :--- |
| **`Navbar`** | `{{Navbar\|TITLE=[[Main Page]]\|CONTENT=[[Page1]] - [[Page2]]}}` | Horizontal navigation bar linking sibling articles. |
| **`SDB navbar`** | `{{SDB navbar}}` | Standard Support Database top navigation bar. |
| **`Wiki editing navbar`** | `{{Wiki editing navbar}}` | Navigation bar for `Help:` editing documentation. |
| **`Wiki maintenance navbar`** | `{{Wiki maintenance navbar}}` | Navigation bar for wiki maintenance pages. |
| **`IW`** | `{{IW}}` or `{{IW\|Exact page name}}` | Adds interwiki links across localized openSUSE wikis **when the target page uses the exact same title**. Place at bottom of page. |
| **`Bug`** | `{{Bug\|123456}}` | Links to openSUSE Bugzilla (`bugzilla.opensuse.org`). |
| **`AI`** | `{{AI\|123456}}` | Links to an Action Item in openSUSE Bugzilla. |
| **`Feature`** | `{{Feature\|number}}` | Links to an openSUSE feature tracker entry. |
| **`Mailinglist`** | `{{Mailinglist\|users\|Description of mailing list}}` | Standardized openSUSE mailing list link. |
| **`User`** | `{{User\|Username}}` | Links to `User:`, `User talk:`, and `Special:Contributions/` (for team lists). |

## Maintenance & Lifecycle Banners (`Help:Maintenance`)

All maintenance banners are placed at the **top of the page** (or section for `Obsolete`) and automatically categorize the page into its maintenance category:

| Template | Verified Syntax | Auto-Category / Purpose |
| :--- | :--- | :--- |
| **`Cleanup`** | `{{Cleanup}}` or `{{Cleanup\|Reason}}` | Article violates wiki guidelines and needs cleanup. |
| **`Expand`** | `{{Expand}}` | Stub article needing expansion (`Category:Pages that need expanding`). |
| **`Update`** | `{{Update\|Leap 15.6}}` | Article needs testing/updating for a newer openSUSE release. |
| **`Obsolete`** | `{{Obsolete}}` or `{{Obsolete\|15.4}}` | Outdated article or section (`Category:Pages that are obsolete`). |
| **`Merge`** | `{{Merge\|Target article}}` | Propose merging duplicate articles. |
| **`Delete`** | `{{Delete\|Reason}}` | Mark page for deletion review. |

## Official Page Boilerplates (for `MultiBoilerplate` or `{{subst:...}}`)

- `Template:Article` — Standard main-namespace article skeleton
- `Template:SDB article` — Support Database (`SDB:`) skeleton
- `Template:Portal` — Bootstrap two-column portal skeleton (use `{{subst:Template:Portal}}`)
- `Template:Application` — Software/application article skeleton (`AppCard`, `AppStream`, `Zypper`)
