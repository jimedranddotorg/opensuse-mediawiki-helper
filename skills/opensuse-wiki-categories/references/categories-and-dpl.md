# openSUSE Wiki Categories, `CategoryTree` & `DynamicPageList`

Distilled from live `Help:Category`, `Help:CategoryTree`, and verified `Category:*` pages on `en.opensuse.org`.

## Core Categorization Rules (`Help:Category`)

1. **Every article belongs to at least one category**, placed at the bottom of the page, one per line:
   ```wikitext
   [[Category:SDB:Networking]]
   [[Category:Networking]]
   ```
2. **Avoid red-linked categories**: Check spelling, capitalization, and singular/plural form (`wiki_lookup.py categories <Prefix>`). If you need a new category, create its `Category:<Name>` page with a short top description stating what **should** and **should not** be placed there, and assign it to at least one parent category.
3. **Fallback broad categories** (when uncertain of a narrow topic category): `Category:Distribution`, `Category:Software`, `Category:Packaging`, `Category:Build Service`, `Category:Hardware`, `Category:Applications`, `Category:SDB:HOWTOs`.
4. **Linking to a category without categorizing the current page**: Use a leading colon `[[:Category:SDB:HOWTOs|HOWTOs]]`.
5. **Sort keys**: Use `[[Category:Portals|{{PAGENAME}}]]` so prefixed namespace pages sort by their topic name instead of `P`.
6. **Never `#REDIRECT` categories**: MediaWiki does not inherit members from redirected category pages.
7. **Avoid template-hidden categorization**: Only official maintenance/stub templates (`{{Expand}}`, `{{Obsolete}}`, etc.) should inject `[[Category:...]]` via `<includeonly>`.
8. **Consult `openSUSE:Wiki team`** before mass renames or structural changes affecting many pages.

## Writing a `Category:<Name>` Description Page

Example modeled on live `Category:SDB`:

```wikitext
Articles covering networking configuration and troubleshooting on openSUSE.
For step-by-step workarounds and bug fixes, use [[:Category:SDB:Networking]] instead.

[[Category:Distribution]]
```

## `CategoryTree` Extension (`Help:CategoryTree`)

Installed on `en.opensuse.org` — renders interactive expandable category hierarchies:

```wikitext
<!-- Show subcategories only (default) -->
<categorytree>SDB</categorytree>

<!-- Show subcategories and member pages, starting expanded 1 level -->
<categorytree mode="pages" depth="1">Hardware</categorytree>

<!-- Compact inline tree without root header -->
<categorytree mode="categories" hideroot="on">Portals</categorytree>
```

Common verified attributes: `mode` (`categories`, `pages`, `all`), `depth` (`0`–`2`), `hideroot` (`on`/`off`), `showcount` (`on`/`off`).

## `DynamicPageList` Extension

Installed on `en.opensuse.org` (`DynamicPageList` Wikimedia variant) — replaces stale hand-maintained article lists on portals and index pages:

```wikitext
<DynamicPageList>
category             = SDB:HOWTOs
count                = 15
order                = descending
ordermethod          = categoryadd
</DynamicPageList>
```

Common directives: `category`, `notcategory`, `namespace`, `count`, `mode` (`unordered`, `ordered`, `none`), `order` (`ascending`, `descending`), `ordermethod` (`categoryadd`, `lastedit`, `title`).

## Wiki Category Maintenance Special Pages

- `[[Special:UncategorizedPages]]` — articles missing categories
- `[[Special:UncategorizedCategories]]` — top-level or orphan categories needing parent categories
- `[[Special:UncategorizedFiles]]` — uploaded files lacking categories
- `[[Special:UnusedCategories]]` — empty categories to clean up or populate
- `[[Special:MostLinkedCategories]]` — crowded categories ready for subcategorization
