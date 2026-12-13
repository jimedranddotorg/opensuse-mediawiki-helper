# openSUSE Wiki Portal Architecture

Verified against live `Help:Portal`, `Template:Portal`, `Portal:Tumbleweed`, and `Help:RSS feeds` on `en.opensuse.org`.

## Bootstrapping a New Portal (`Help:Portal`)

1. Create `Portal:<Topic>` with the literal wikitext `{{subst:Template:Portal}}` (or choose the Portal boilerplate from `MultiBoilerplate`) and save.
2. Return to `Portal:<Topic>` and follow the red subpage edit links (`/Intro`, `/Topics`, `/News`, `/TODO`, `/Screenshots`, `/Navigation`) to fill in each box without editing the main portal layout.
3. Keep the standard Bootstrap layout and color scheme so openSUSE portals look consistent.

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
| `Portal:<Topic>/Topics` | Organized bullet lists, `<categorytree>`, or `<DynamicPageList>` listings for the topic. |
| `Portal:<Topic>/News` | Release updates or an `<rss>` feed block. |
| `Portal:<Topic>/TODO` | Open contributor tasks, wanted articles, and review requests. |
| `Portal:<Topic>/Navigation` | Links to related portals, documentation, mailing lists (`{{Mailinglist}}`), Matrix/forums, and Bugzilla. |
| `Portal:<Topic>/Screenshots` *(or `/Screenshots/1..N`)* | Rotating screenshots driven by `{{Random portal component}}`. |

## Embedding RSS Feeds in Portal `/News` (`Help:RSS feeds`)

```wikitext
<rss max="5" date="M d">https://planet.opensuse.org/global/rss20.xml</rss>
```

- **No redirect following**: `<rss>` does not follow HTTP 301/302 redirects, so supply the final direct feed URL.
- **Release portals**: Distribution portals (such as `Portal:Tumbleweed`) can transclude shared release info via `{{Portal:Distribution/Releases}}`.
- **Sorting in `Category:Portals`**: Always use `[[Category:Portals|{{PAGENAME}}]]` so portals sort by topic name rather than all landing under `P`.
