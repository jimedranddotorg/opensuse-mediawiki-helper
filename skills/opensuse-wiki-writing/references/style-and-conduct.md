# openSUSE Wiki Style Guide & Code of Conduct

Distilled from live `Help:Style`, `Help:Editing`, `Help:Category`, `openSUSE:Guiding principles`, and `Code of Conduct` on `en.opensuse.org`.

## Code of Conduct & Guiding Principles

The openSUSE Community Code of Conduct explicitly applies to **all openSUSE wikis across all languages** (`en.opensuse.org`, `de.opensuse.org`, etc.):

- **Welcoming and inclusive language**: Write respectfully for readers of all experience levels and backgrounds; do not penalize non-native English speakers.
- **Assume good faith & civility**: Keep edits, talk-page comments, and edit summaries constructive and focused on what helps the community.
- **Zero exclusionary or hostile phrasing**: Avoid derogatory remarks, insults, sarcasm aimed at users or other distributions, sexualized language, or toilet humor.
- **Guiding principles**: Document open, transparent, standards-based, user-helpful workflows; respect upstream projects and fellow contributors' work.

## Writing Style (`Help:Style`)

### Tone & Conciseness
- Use a **neutral, third-person** technical tone. Avoid personal pronouns (`I`, `We`, `my`) in documentation articles.
- Keep articles **short, clear, and concise**. Cut redundant filler and keep visual formatting consistent from top to bottom.
- **Do not duplicate effort**: Before creating a new page, search existing articles and `[[:Category:SDB:HOWTOs]]` and improve an existing page instead if one already covers the topic.

### Page Titles & Section Titles
- Keep titles **short and clear**.
- **No CamelCase** (use spaces: `Standard templates`, not `StandardTemplates`).
- **Sentence case** (same capitalization style as Wikipedia: capitalize first word and proper nouns only).
- **No colons (`:`) inside page titles** outside the MediaWiki namespace prefix (`SDB:`, `Portal:`, `HCL:`, `openSUSE:`).
- Stick to alphanumeric ASCII characters (`[A-Za-z0-9]`) and spaces; avoid special characters.
- Do not repeat the article title as the first section heading.
- Do not name the first section `About` or `Introduction` — the opening paragraph or `{{Intro|...}}` already serves that role.
- Use short, telegraphic section titles so the auto-generated Table of Contents stays scannable.
- Start headings at `==` (level 2), never `=`, and place `----` before subsequent level-2 headings.
- Never put wiki links inside section headings; link the term on first use in the section text.

### Branding & Spelling Rules
- **`openSUSE`** is the **only** valid capitalization. Never write `OpenSUSE`, `openSuSE`, `OpenSuse`, or `Opensuse`.
- Because MediaWiki capitalizes the first letter of page titles by default, include `{{Lowercase title}}` on any page whose title begins with `openSUSE` (e.g., `openSUSE:Wiki team` or `openSUSE Tumbleweed` — wait: namespace prefix `openSUSE:` is already lowercase, while main-namespace pages starting with `openSUSE` need `{{Lowercase title}}`).
- Do **not** insert trademark symbols (`®`, `™`, `©`) in prose.
- Do **not** use deprecated names `SuSE Linux` or `SUSE Linux` unless explicitly referencing historical releases (10.1 and earlier) or SUSE Linux Enterprise (`SLES` / `SLED`).
- Spell out acronyms on first occurrence followed by the abbreviation in parentheses, e.g., `Open Build Service (OBS)`, `Hardware Compatibility List (HCL)`.

### Variables & Inexperienced User Safety
- Use `<username>` for user-specific paths, e.g., `<code>/home/&lt;username&gt;</code>`.
- Use **`sdX`** (capital `X`) or `/dev/sdX` for block/storage devices so blind copy-paste triggers a harmless "file not found" error instead of wiping `/dev/sda`.
- Explicitly tell readers to substitute `<username>`, `/dev/sdX`, or `<interface>` with their actual values.
- Place a `{{Warning|...}}` callout before destructive root commands (`dd`, `rm -rf`, `fdisk`, `mkfs`, `wipefs`, partition editing).
- Example of safe vs. unsafe command formatting from `Help:Style`:
  - Wrong: `{{Rootshell|command=dd if=openSUSE.iso of=/dev/sda}}`
  - Right: `{{Rootshell|command=dd if=openSUSE.iso of=/dev/sdX}}`

### Formatting Elements (`Help:Style`)
- Keyboard keys: `<code>F5</code>`, `<code>Tab</code>`, `<code>Ctrl+Alt+F1</code>`
- File and directory paths: `<code>/usr/lib/os-release</code>`, `<code>/etc/zypp/repos.d/</code>`
- User shell commands: `{{Usershell|command=...|output=...}}` (escape any `|` as `{{!}}`)
- Root shell commands: `{{Rootshell|command=...|output=...}}` (escape any `|` as `{{!}}`)
- Generic shell/output block: `{{Shell|...}}` or `<syntaxhighlight lang="bash">...</syntaxhighlight>` for multi-line scripts
- Package installation: `{{Zypper|package1 package2}}`
- Meeting minutes/transcripts: `<div class="minutes">...</div>`
- Editorial comments: put discussions on the page's Talk page, or hide editor notes inside `<!-- ... -->`.

### Categorization Rules (`Help:Category`)
- Every content article **must belong to at least one existing category**.
- Place categories at the bottom of the page, **one category per line**:
  ```wikitext
  [[Category:SDB:Storage]]
  [[Category:Filesystems]]
  ```
- Avoid red-linked (non-existent) categories: verify category spelling, case, and singular/plural form against `en.opensuse.org/api.php` first.
- If creating a genuinely new category, ensure its `Category:<Name>` page explains what belongs in it and what does not.
- Avoid hiding article categorization inside custom templates unless it is an official maintenance/stub template (`{{Expand}}`, `{{Obsolete}}`, etc.).
- Do not `#REDIRECT` category pages — MediaWiki does not propagate membership through redirected categories.
- When unsure of a narrow category, use an established broad category (e.g., `Category:Distribution`, `Category:Software`, `Category:Packaging`, `Category:Build Service`, `Category:SDB:HOWTOs`).

### Images & Copyright
- Only embed images that are owned by the author, public domain, or licensed under `openSUSE:Copyrights`.
- Always record origin, author name, and creation date on the `File:` description page (never just "created by me").

### Edit Summaries
Every edit or draft should ship with a clear, concise MediaWiki edit summary:
- New page: `Create SDB guide for <topic> on openSUSE Tumbleweed and Leap 15.6`
- Update: `Update zypper commands for Leap 16.0 and add MicroOS transactional-update section`
- Cleanup: `Fix heading hierarchy, replace /dev/sda with /dev/sdX, and add Category:SDB:Storage`
