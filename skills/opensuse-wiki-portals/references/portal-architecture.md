# openSUSE Wiki Portal Architecture

Verified against live `Help:Portal`, `Template:Portal`, `Portal:Tumbleweed`, and `Help:RSS feeds` on `en.opensuse.org`.

## Bootstrapping a New Portal (`Help:Portal`)

1. Create `Portal:<Topic>` with the literal content `{{subst:Template:Portal}}` (or pick the Portal boilerplate from the `MultiBoilerplate` dropdown) and save.
2. Return to `Portal:<Topic>` and click the red subpage edit links (`/Intro`, `/Topics`, `/News`, `/TODO`, `/Screenshots`, `/Navigation`) to populate each box without cluttering the main portal layout page.
3. Preserve the standard Bootstrap layout and color scheme so all openSUSE portals keep a consistent visual identity.

## Modern Chameleon (Bootstrap 4.1) Portal Skeleton

Based on live `Portal:Tumbleweed` and `Template:Portal`:

```wikitext
<!-- This page was created using Template:Portal -->
<div class="row">
<div id="portal-left-column" class="col-md-8">
{{Card
|header=Welcome to the '''{{PAGENAME}}''' portal! {{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/Intro}}
|body={{:{{FULLPAGENAME}}/Intro}}
}}
{{Card
|header='''Topics''' {{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/Topics}}
|body={{:{{FULLPAGENAME}}/Topics}}
}}
{{Card
|header='''News''' {{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/News}}
|body={{:{{FULLPAGENAME}}/News}}
|footer=[https://news.opensuse.org/ More news...]
}}
{{Card
|header='''TODO''' {{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/TODO}}
|body={{:{{FULLPAGENAME}}/TODO}}
}}
</div><!-- /#portal-left-column -->
<div id="portal-right-column" class="col-md-4">
{{Random portal component
|max=5
|header='''Screenshots''' {{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/Screenshots}}
|footer=More pictures...
|subpage=Screenshots
}}
{{Card
|header='''Navigation''' {{Edit button|class=float-right btn-sm|{{FULLPAGENAME}}/Navigation}}
|body={{:{{FULLPAGENAME}}/Navigation}}
}}
</div><!-- /#portal-right-column -->
</div><!-- /.row -->

__NOTOC__ __NOEDITSECTION__

[[Category:Portals|{{PAGENAME}}]]
```

## Standard Portal Subpages

| Subpage | Purpose |
| :--- | :--- |
| `Portal:<Topic>/Intro` | Short lead summary and key entry links (no heavy headings). |
| `Portal:<Topic>/Topics` | Curated bulleted links, `<categorytree>`, or `<DynamicPageList>` listings for the topic. |
| `Portal:<Topic>/News` | Release announcements or `<rss>` feed embed. |
| `Portal:<Topic>/TODO` | Open contributor tasks, wanted articles, and review requests. |
| `Portal:<Topic>/Navigation` | Links to related portals, documentation, mailing lists (`{{Mailinglist}}`), Matrix/forums, and Bugzilla. |
| `Portal:<Topic>/Screenshots` *(or `/Screenshots/1..N`)* | Rotating screenshots driven by `{{Random portal component}}`. |

## Embedding RSS Feeds in Portal `/News` (`Help:RSS feeds`)

```wikitext
<rss max="5" date="M d">https://planet.opensuse.org/global/rss20.xml</rss>
```

- **No redirect following**: `<rss>` does **not** follow HTTP 301/302 redirects — always verify the final direct feed URL.
- **Release portals**: Distribution portals (e.g., `Portal:Tumbleweed`) can also transclude shared release info via `{{Portal:Distribution/Releases}}`.
- **Sorting in `Category:Portals`**: Always use the sort key `[[Category:Portals|{{PAGENAME}}]]` so portals alphabetize by topic name rather than all sorting under `P`.
