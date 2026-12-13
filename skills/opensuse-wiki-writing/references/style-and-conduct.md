# openSUSE Wiki Style Guide, Code of Conduct & Plain Technical Writing

Distilled from live `Help:Style`, `Help:Editing`, `Help:Category`, `openSUSE:Guiding principles`, and `Code of Conduct` on `en.opensuse.org`, paired with strict anti-AI-slop rules so drafts read like genuine community documentation.

## Code of Conduct & Guiding Principles

The openSUSE Community Code of Conduct applies to **all openSUSE wikis across all languages** (`en.opensuse.org`, `de.opensuse.org`, and every other subdomain):

- Write in welcoming, inclusive language for readers of all skill levels; never mock beginners or non-native speakers.
- Assume good faith in edits, talk pages, and edit summaries.
- Keep articles free of insults, exclusionary jokes, sarcasm aimed at other distributions, sexualized language, or toilet humor.
- Respect upstream documentation and fellow contributors' work.

## No AI Slop (Plain Technical Prose)

Wiki readers come for working steps, not filler. Write like an experienced Linux user documenting a fix for another user:

- **Cut stock AI vocabulary.** Skip inflated or vague filler words such as `delve`, `tapestry`, `testament`, `pivotal`, `seamless`, `comprehensive`, `robust`, `leverage`, `embark`, `elevate`, `in conclusion`, `furthermore`, and `moreover`. Name the concrete tool, flag, file, or behavior instead.
- **State facts directly.** Drop staged contrasts ("not just X, but also Y"), theatrical one-line closers ("That is the real win", "Overall, this makes..."), and meta-openers ("In today's Linux world..."). Stop when the instructions end.
- **Keep punctuation plain.** Avoid sprinkling em dashes everywhere; use commas, colons, parentheses, semicolons, or shorter sentences instead. Skip exclamation marks in technical prose.
- **Avoid bullet-label spam and forced triads.** Use prose when a sentence reads better than a 6-item bold-prefixed bullet list, and don't pad lists to three items just for symmetry.
- **Never leave chatbot wrappers in wikitext.** Strip phrases like "Sure, here is the article" or "I hope this helps" before saving.
- **Never fabricate specifics.** Do not invent Bugzilla IDs, `.ymp` URLs, AppStream IDs, package names, or kernel version claims. Verify them via `en.opensuse.org/api.php` or mark them explicitly with an HTML comment (`<!-- TODO: verify package name -->`) for the human editor.

## Writing Style (`Help:Style`)

### Tone & Conciseness
- Use neutral third-person prose. Avoid `I`, `We`, and `my` in documentation pages.
- Keep sections short and direct. Readers skip bloated tutorials.
- Search existing articles and `[[:Category:SDB:HOWTOs]]` before creating a new page; improve an existing guide instead of splitting the topic across duplicates.

### Page Titles & Headings
- Keep titles short, clear, and in sentence case (capitalize the first word and proper nouns only).
- Avoid CamelCase (`Standard templates`, not `StandardTemplates`), special characters, and colons inside titles outside the namespace prefix (`SDB:`, `Portal:`, `HCL:`, `openSUSE:`).
- Do not repeat the article title as the first heading, and do not name the first section `About` or `Introduction`. The lead paragraph or `{{Intro|...}}` already fills that role.
- Start headings at `==` (level 2), never `=`, and place `----` before each subsequent level-2 heading.
- Keep wiki links out of headings; link the term on first mention in the body instead.

### Branding & Spelling
- **`openSUSE`** is the only valid spelling. Never write `OpenSUSE`, `openSuSE`, `OpenSuse`, or `Opensuse`.
- MediaWiki capitalizes the first letter of page titles by default, so put `{{Lowercase title}}` on any main-namespace page whose title begins with `openSUSE`.
- Omit trademark symbols (`®`, `™`, `©`) in wiki text.
- Avoid deprecated `SuSE Linux` / `SUSE Linux` unless explicitly citing historical pre-10.2 releases or SUSE Linux Enterprise (`SLES` / `SLED`).
- Spell out acronyms on first mention followed by the abbreviation in parentheses, e.g., `Open Build Service (OBS)` or `Hardware Compatibility List (HCL)`.

### Variables & User Safety
- Write `<username>` for user-specific paths (`<code>/home/&lt;username&gt;</code>`).
- Use **`/dev/sdX`** (capital `X`) for block devices so blind copy-paste fails safely instead of wiping `/dev/sda`.
- Tell readers which placeholders they must replace (`<username>`, `/dev/sdX`, `<interface>`).
- Put `{{Warning|...}}` directly before destructive root commands (`dd`, `rm -rf`, `fdisk`, `mkfs`, `wipefs`).
  - Unsafe: `{{Rootshell|command=dd if=openSUSE.iso of=/dev/sda}}`
  - Safe: `{{Rootshell|command=dd if=openSUSE.iso of=/dev/sdX}}`

### Inline Formatting (`Help:Style`)
- Keyboard keys: `<code>F5</code>`, `<code>Tab</code>`, `<code>Ctrl+Alt+F1</code>`
- File and directory paths: `<code>/usr/lib/os-release</code>`, `<code>/etc/zypp/repos.d/</code>`
- Shell commands: `{{Usershell|command=...|output=...}}`, `{{Rootshell|command=...|output=...}}`, `{{Shell|...}}`, or `<syntaxhighlight lang="bash">` for multi-line blocks (escape `|` inside template parameters as `{{!}}`).
- Package installs: `{{Zypper|package1 package2}}`
- Meeting transcripts: `<div class="minutes">...</div>`
- Editor discussions belong on the Talk page; inline editor notes go in `<!-- ... -->`.

### Categorization (`Help:Category`)
- Assign every article to at least one existing category at the bottom of the page, one per line:
  ```wikitext
  [[Category:SDB:Storage]]
  [[Category:Filesystems]]
  ```
- Verify category spelling, case, and singular/plural form via `en.opensuse.org/api.php` to avoid red-linked categories.
- When creating a new category, write a brief explanation on `Category:<Name>` describing what belongs there and add a parent category.
- Do not `#REDIRECT` category pages (MediaWiki does not merge members across category redirects), and avoid hiding normal categories inside custom templates.
- Broad fallback categories when unsure: `Category:Distribution`, `Category:Software`, `Category:Packaging`, `Category:Build Service`, `Category:Hardware`, `Category:SDB:HOWTOs`.

### Images & Copyright
- Upload only images you own, public-domain assets, or media licensed under `openSUSE:Copyrights` (`Terms of site`, GFDL 1.2).
- Note the origin, author name, and creation date on the `File:` description page rather than writing "created by me".

### Edit Summaries
Ship a clear one-line summary with every draft:
- New page: `Create SDB guide for <topic> on openSUSE Tumbleweed and Leap 15.6`
- Update: `Update zypper steps for Leap 16.0 and add MicroOS transactional-update commands`
- Cleanup: `Fix heading levels, change /dev/sda to /dev/sdX, and add Category:SDB:Storage`
