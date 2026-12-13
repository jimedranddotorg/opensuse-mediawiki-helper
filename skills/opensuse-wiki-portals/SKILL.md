---
name: opensuse-wiki-portals
description: "Create, structure, and maintain Portal: pages and modular portal subpages on openSUSE Wiki (en.opensuse.org). Use when bootstrapping a new Portal:<Topic> with Template:Portal, arranging Chameleon Bootstrap 4.1 Card layouts, wiring /Intro /Topics /News /TODO /Navigation /Screenshots subpages, or embedding RSS feeds in portals."
---

# openSUSE Wiki Portals (`Portal:`)

Build and maintain **openSUSE Wiki `Portal:`** topic hubs matching `Help:Portal`, `Template:Portal`, and live portals such as `Portal:Tumbleweed` on `en.opensuse.org`.

## Steps

1. **Check existing portals and subpages.**
   Look up namespace `102` before creating a new portal:
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<Topic>" --namespace 102`
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "Portal:<Topic>"`

2. **Follow the Chameleon Bootstrap 4.1 portal layout.**
   Read [`references/portal-architecture.md`](references/portal-architecture.md) for the verified two-column structure (`<div class="row">` with `<div class="col-md-8">` on the left and `<div class="col-md-4">` on the right). Keep content out of the main portal page by transcluding modular subpages (`{{:{{FULLPAGENAME}}/Intro}}`, `/Topics`, `/News`, `/TODO`, `/Navigation`, `/Screenshots`) paired with `{{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/<Subpage>}}`.

3. **Draft the portal and its subpages.**
   - For a new portal, start from `{{subst:Template:Portal}}` (or `MultiBoilerplate`) so styling stays consistent across openSUSE portals, or output the clean Chameleon `{{Card}}` layout used by `Portal:Tumbleweed`.
   - Include `__NOTOC__ __NOEDITSECTION__` and `[[Category:Portals|{{PAGENAME}}]]` (plus a topic category such as `[[Category:Tumbleweed]]`).
   - When adding an RSS feed in `/News`, use `<rss max="5" date="M d">https://direct-feed-url</rss>` (`<rss>` does not follow HTTP redirects).
   - Wrap interwiki links in `<noinclude>...</noinclude>` at the bottom.
   - Return the main `Portal:<Topic>` wikitext, initial subpage drafts (`/Intro`, `/Topics`, `/Navigation`), categories, and concise edit summaries.
