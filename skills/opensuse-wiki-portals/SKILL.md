---
name: opensuse-wiki-portals
description: "Create, structure, and maintain Portal: pages and modular portal subpages on openSUSE Wiki (en.opensuse.org). Use when bootstrapping a new Portal:<Topic> with Template:Portal, arranging Chameleon Bootstrap 4.1 Card layouts, wiring /Intro /Topics /News /TODO /Navigation /Screenshots subpages, or embedding RSS feeds in portals."
---

# openSUSE Wiki Portals (`Portal:`)

Create and maintain **openSUSE Wiki `Portal:`** hubs following `Help:Portal`, `Template:Portal`, and live portal examples such as `Portal:Tumbleweed` on `en.opensuse.org`.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Check existing portals and subpages**:
   - Verify whether `Portal:<Topic>` or sibling subpages already exist:
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<Topic>" --namespace 102`
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "Portal:<Topic>"`
   - *Completion criterion*: Confirmed whether bootstrapping a new portal or updating an existing portal and its subpages.

2. **Consult [`references/portal-architecture.md`](references/portal-architecture.md)**:
   - Follow the Chameleon (Bootstrap 4.1) two-column layout (`<div class="row">` with `<div class="col-md-8">` left column and `<div class="col-md-4">` right column).
   - Keep portal content modular by transcluding dedicated subpages (`{{:{{FULLPAGENAME}}/Intro}}`, `/Topics`, `/News`, `/TODO`, `/Navigation`, `/Screenshots`) paired with `{{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/<Subpage>}}`.
   - *Completion criterion*: Column structure, cards, and subpage list are defined.

3. **Draft the main portal page and subpages**:
   - For brand-new portals, instruct `{{subst:Template:Portal}}` (or `MultiBoilerplate`) to preserve consistent openSUSE portal styling (`Help:Portal`), or provide clean Chameleon `{{Card}}` markup matching `Portal:Tumbleweed`.
   - Include `__NOTOC__ __NOEDITSECTION__` and `[[Category:Portals|{{PAGENAME}}]]` (plus topic category, e.g., `[[Category:Tumbleweed]]`).
   - If adding an RSS feed card (`/News`), use `<rss max="5" date="M d">https://final-non-redirect-url</rss>` (`Help:RSS feeds` warns that `<rss>` does not follow HTTP redirects).
   - Keep interwiki links inside `<noinclude>...</noinclude>` at the bottom when the portal page might be referenced/transcluded.
   - *Completion criterion*: Main `Portal:<Topic>` wikitext, initial subpage drafts (`/Intro`, `/Topics`, `/Navigation`), categories, and concise edit summaries are ready.
