# openSUSE MediaWiki Helper Skills

A self-contained 10-skill suite of **AI agent skills** for drafting, linting, templating, categorizing, maintaining, embedding media, and translating **openSUSE Wiki** (`https://en.opensuse.org` and sister language subdomains) articles.

Every rule, namespace, extension list, template catalog, and interwiki prefix in this repository is verified against the live `en.opensuse.org` MediaWiki 1.37.6 installation, Chameleon (Bootstrap 4.1) skin, `Help:Style`, `Help:Template`, `Help:Standard templates`, `Help:Namespace`, `Help:Category`, `Help:Portal`, `Help:Maintenance`, `Help:Archiving articles`, `Help:Icon`, `Help:Colors`, `Help:GitHub inclusion`, `Help:InputBox`, `Help:RSS feeds`, `Help:Video`, `SDB:Howto`, `openSUSE:Guiding principles`, `Terms of site`, and the openSUSE `Code of Conduct`.

## Included Skills (10)

| # | Skill | Purpose |
|---:| :--- | :--- |
| 1 | **`opensuse-wiki-writing`** | Core MediaWiki 1.37 wikitext authoring & linting across all openSUSE Wiki namespaces, current distros & tools (Tumbleweed, Slowroll, Leap 15.6/16.0, MicroOS/Aeon/Kalpa, `zypper`, `transactional-update`, `opi`, OBS, Agama/YaST), Code of Conduct compliance, and the read-only `en.opensuse.org/api.php` lookup + linter CLI (`scripts/wiki_lookup.py`). |
| 2 | **`opensuse-wiki-templates`** | Verified catalog of openSUSE Wiki callouts, shell boxes (`{{Usershell}}`, `{{Rootshell}}`, `{{Zypper}}`), cards (`{{Card}}`, `{{AppCard}}`), maintenance banners, navbars, `ParserFunctions` logic, and `Help:Template` authoring + mandatory `/doc` subpages. |
| 3 | **`opensuse-wiki-translation`** | Translating and synchronizing pages across openSUSE's separate language subdomains (`en`, `de`, `es`, `fr`, `it`, `ja`, `zh`, `id`, etc.) and managing interwiki links (`[[lang:Title]]` and `{{IW}}`) without relying on the absent Wikimedia `Translate` extension. |
| 4 | **`opensuse-wiki-sdb`** | Authoring and updating Support Database (`SDB:`) HOWTO and troubleshooting guides (`Situation/Procedure` & `Symptom/Cause/Solution`), root-command safety (`/dev/sdX`, `<username>`), dual `zypper` + `transactional-update` workflows, and `Category:SDB:*` taxonomy. |
| 5 | **`opensuse-wiki-portals`** | Bootstrapping and maintaining `Portal:` hubs (`{{subst:Template:Portal}}`), Chameleon Bootstrap 4.1 two-column `{{Card}}` grids, modular subpages (`/Intro`, `/Topics`, `/News`, `/TODO`, `/Screenshots`, `/Navigation`), and `<rss>` news feeds. |
| 6 | **`opensuse-wiki-hcl`** | Documenting Hardware Compatibility List (`HCL:`) tables (`HCL:Laptops`, `HCL:Network (Wireless)`, `HCL:Printers`, etc.), PCI/USB hardware IDs (`lspci -nn`, `lsusb`), kernel/driver status, `{{Bug}}` and `[[SDB:...]]` cross-links, and `[[Category:Hardware]]`. |
| 7 | **`opensuse-wiki-applications`** | Authoring Main-namespace software overview pages using `Template:Application`, `{{AppCard}}`, `{{AppStream}}`, `{{Zypper}}`, `{{OCI}}`, Flatpak/Flathub instructions for Aeon/Kalpa, and `[[Category:Applications]]`. |
| 8 | **`opensuse-wiki-categories`** | Designing and auditing `Category:` hierarchies, writing `Category:*` description pages, building interactive `<categorytree>` and auto-updated `<DynamicPageList>` indexes, and fixing red-linked or uncategorized pages. |
| 9 | **`opensuse-wiki-maintenance`** | Applying lifecycle banners (`{{Cleanup}}`, `{{Expand}}`, `{{Update}}`, `{{Obsolete}}`, `{{Merge}}`, `{{Delete}}`), archiving release-bound docs into `Archive:`, working with FlaggedRevs page validation, release-cycle redirects, and modernizing legacy pre-systemd/YaST docs. |
| 10 | **`opensuse-wiki-media-and-embeds`** | Working with images, GFDL 1.2 copyright attribution (`openSUSE:Copyrights`), Tango `Help:Icon` assets, `Help:Colors` brand hex codes, `{{#github:...}}` transclusions, `<inputbox>`, `<rss>`, and `<videoflash>` embeds. |

## Installation (`skills.sh`)

Install all 10 skills globally:

```bash
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g
```

Or install individual skills:

```bash
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g --skill opensuse-wiki-writing opensuse-wiki-sdb opensuse-wiki-templates
```

## Read-Only Wiki Lookup & Linter CLI

`skills/opensuse-wiki-writing/scripts/wiki_lookup.py` uses only the Python 3 standard library and performs strictly read-only queries against `*.opensuse.org/api.php`:

```bash
# Inspect an existing wiki page
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py page "Help:Style"

# Verify a template exists and print its /doc
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py template Info

# Search existing categories
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py categories SDB

# Lint a local wikitext draft (and verify every {{Template}} live)
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py lint draft.wiki --verify-templates
```

## License & Attribution

- This repository is licensed under the **GNU General Public License v2.0 or later (`GPL-2.0-or-later`)** — see [LICENSE](LICENSE).
- openSUSE Wiki guidelines and conventions referenced here originate from the [openSUSE Wiki](https://en.opensuse.org/) community (whose non-software wiki content is published under GFDL 1.2). openSUSE® is a trademark of SUSE LLC.
