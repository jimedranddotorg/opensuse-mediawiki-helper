# openSUSE MediaWiki Helper Skills

Ten self-contained **AI agent skills** for writing, linting, templating, categorizing, maintaining, embedding media, and translating **openSUSE Wiki** (`https://en.opensuse.org` and sister language subdomains) articles.

Rules, namespaces, installed extensions, templates, and interwiki prefixes are checked against the live `en.opensuse.org` MediaWiki 1.37.6 instance (Chameleon Bootstrap 4.1 skin), `Help:Style`, `Help:Template`, `Help:Standard templates`, `Help:Namespace`, `Help:Category`, `Help:Portal`, `Help:Maintenance`, `Help:Archiving articles`, `Help:Icon`, `Help:Colors`, `Help:GitHub inclusion`, `Help:InputBox`, `Help:RSS feeds`, `Help:Video`, `SDB:Howto`, `openSUSE:Guiding principles`, `Terms of site`, and the openSUSE `Code of Conduct`.

All skills enforce plain technical prose and block common AI-slop tells (puffery vocabulary, chatbot wrappers, staged contrasts, and fabricated Bugzilla IDs or package names).

## Included Skills (10)

| # | Skill | Scope |
|---:| :--- | :--- |
| 1 | **`opensuse-wiki-writing`** | Core MediaWiki 1.37 wikitext drafting and linting across all namespaces, current distros and tools (Tumbleweed, Slowroll, Leap 15.6/16.0, MicroOS/Aeon/Kalpa, `zypper`, `transactional-update`, `opi`, OBS, Agama/YaST), Code of Conduct compliance, anti-AI-slop rules, and the read-only `en.opensuse.org/api.php` lookup/linter CLI (`scripts/wiki_lookup.py`). |
| 2 | **`opensuse-wiki-templates`** | Verified catalog of openSUSE Wiki callouts, shell boxes (`{{Usershell}}`, `{{Rootshell}}`, `{{Zypper}}`), cards (`{{Card}}`, `{{AppCard}}`), maintenance banners, navbars, `ParserFunctions` logic, and `Help:Template` authoring with mandatory `/doc` subpages. |
| 3 | **`opensuse-wiki-translation`** | Translating and syncing pages across openSUSE's separate language subdomains (`en`, `de`, `es`, `fr`, `it`, `ja`, `zh`, `id`, etc.) and managing interwiki links (`[[lang:Title]]` and `{{IW}}`) without the absent Wikimedia `Translate` extension. |
| 4 | **`opensuse-wiki-sdb`** | Support Database (`SDB:`) HOWTO and troubleshooting guides (`Situation/Procedure` and `Symptom/Cause/Solution`), root-command safety (`/dev/sdX`, `<username>`), dual `zypper` and `transactional-update` steps, and `Category:SDB:*` taxonomy. |
| 5 | **`opensuse-wiki-portals`** | Bootstrapping and maintaining `Portal:` hubs (`{{subst:Template:Portal}}`), Chameleon Bootstrap 4.1 two-column `{{Card}}` grids, modular subpages (`/Intro`, `/Topics`, `/News`, `/TODO`, `/Screenshots`, `/Navigation`), and `<rss>` feeds. |
| 6 | **`opensuse-wiki-hcl`** | Hardware Compatibility List (`HCL:`) tables (`HCL:Laptops`, `HCL:Network (Wireless)`, `HCL:Printers`, etc.), PCI/USB hardware IDs (`lspci -nn`, `lsusb`), kernel/driver status, `{{Bug}}` and `[[SDB:...]]` links, and `[[Category:Hardware]]`. |
| 7 | **`opensuse-wiki-applications`** | Main-namespace software pages using `Template:Application`, `{{AppCard}}`, `{{AppStream}}`, `{{Zypper}}`, `{{OCI}}`, Flatpak/Flathub steps for Aeon/Kalpa, and `[[Category:Applications]]`. |
| 8 | **`opensuse-wiki-categories`** | Designing and auditing `Category:` trees, writing `Category:*` description pages, building `<categorytree>` and `<DynamicPageList>` indexes, and cleaning up red-linked or uncategorized pages. |
| 9 | **`opensuse-wiki-maintenance`** | Lifecycle banners (`{{Cleanup}}`, `{{Expand}}`, `{{Update}}`, `{{Obsolete}}`, `{{Merge}}`, `{{Delete}}`), `Archive:` policy, FlaggedRevs page validation, release-cycle redirects, and modernizing legacy pre-systemd/YaST guides. |
| 10 | **`opensuse-wiki-media-and-embeds`** | Images, GFDL 1.2 copyright attribution (`openSUSE:Copyrights`), Tango `Help:Icon` files, `Help:Colors` brand hex codes, `{{#github:...}}` transclusions, `<inputbox>`, `<rss>`, and `<videoflash>` embeds. |

## Installation (`skills.sh`)

Install all 10 skills globally:

```bash
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g
```

Or install specific skills:

```bash
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g --skill opensuse-wiki-writing opensuse-wiki-sdb opensuse-wiki-templates
```

## Read-Only Wiki Lookup & Linter CLI

`skills/opensuse-wiki-writing/scripts/wiki_lookup.py` uses only the Python 3 standard library and performs read-only queries against `*.opensuse.org/api.php`:

```bash
# Inspect an existing wiki page
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py page "Help:Style"

# Verify a template exists and print its /doc
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py template Info

# Search existing categories
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py categories SDB

# Lint a local wikitext draft (checks Help:Style, AI slop, and live {{Template}} existence)
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py lint draft.wiki --verify-templates
```

## License & Attribution

- Licensed under the **GNU General Public License v2.0 or later (`GPL-2.0-or-later`)** (see [LICENSE](LICENSE)).
- openSUSE Wiki rules and templates referenced here come from the [openSUSE Wiki](https://en.opensuse.org/) community (whose non-software wiki content is licensed under GFDL 1.2). openSUSE® is a trademark of SUSE LLC.
