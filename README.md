# openSUSE MediaWiki Helper Skills

A self-contained suite of **AI agent skills** for drafting, linting, templating, and translating **openSUSE Wiki** (`https://en.opensuse.org` and sister language subdomains) articles.

Every rule, namespace, extension list, template catalog, and interwiki prefix in this repository is grounded in the live `en.opensuse.org` MediaWiki 1.37.6 installation, Chameleon (Bootstrap 4.1) skin, `Help:Style`, `Help:Template`, `Help:Standard templates`, `Help:Namespace`, `Help:Category`, `openSUSE:Guiding principles`, and the openSUSE `Code of Conduct`.

## Included Skills

| Skill | Purpose |
| :--- | :--- |
| **`opensuse-wiki-writing`** | Self-contained MediaWiki 1.37 wikitext authoring & linting for all openSUSE Wiki namespaces (`Main`, `SDB:`, `Portal:`, `HCL:`, `openSUSE:`, `Archive:`, `Book:`, `Help:`, `Category:`, `File:`, `User:`), current openSUSE distros & tools (Tumbleweed, Slowroll, Leap 15.6/16.0, MicroOS/Aeon/Kalpa, `zypper`, `transactional-update`, `opi`, OBS, Agama/YaST), Code of Conduct compliance, and a read-only `en.opensuse.org/api.php` lookup + linter script (`scripts/wiki_lookup.py`). |
| **`opensuse-wiki-templates`** | Verified catalog of openSUSE Wiki callouts, shell boxes (`{{Usershell}}`, `{{Rootshell}}`, `{{Zypper}}`), cards (`{{Card}}`, `{{AppCard}}`), maintenance banners, navbars, and `Help:Template` authoring + mandatory `/doc` subpage guidelines. |
| **`opensuse-wiki-translation`** | Translating and synchronizing pages across openSUSE's separate language subdomains (`en`, `de`, `es`, `fr`, `it`, `ja`, `zh`, etc.) and managing interwiki links (`[[lang:Title]]` and `{{IW}}`) without relying on the absent Wikimedia `Translate` extension. |

## Installation (`skills.sh`)

Install all 3 skills globally:

```bash
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g
```

Or install an individual skill:

```bash
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g --skill opensuse-wiki-writing
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g --skill opensuse-wiki-templates
npx skills add jimedranddotorg/opensuse-mediawiki-helper -g --skill opensuse-wiki-translation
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

# Lint a local wikitext draft (and optionally verify every {{Template}} live)
python3 skills/opensuse-wiki-writing/scripts/wiki_lookup.py lint draft.wiki --verify-templates
```

## Attribution & License

- Skill instructions and tooling in this repository are released under the [MIT License](LICENSE).
- openSUSE Wiki conventions and guidelines referenced here originate from the [openSUSE Wiki](https://en.opensuse.org/) community (`Help:Style`, `Help:Template`, `Help:Standard templates`, `Help:Namespace`, `Help:Category`, `Help:Language wikis`, `openSUSE:Guiding principles`, and `Code of Conduct`). openSUSE® is a trademark of SUSE LLC.
