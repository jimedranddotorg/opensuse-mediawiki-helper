# openSUSE Wiki Categories, `CategoryTree` & `DynamicPageList`

Distilled from live `Help:Category`, `Help:CategoryTree`, and verified `Category:*` pages on `en.opensuse.org`.

## Core Categorization Rules (`Help:Category`)

1. **Assign every content article to at least one category** at the bottom of the page, one per line:
   ```wikitext
   [[Category:SDB:Networking]]
   [[Category:Networking]]
   ```
2. **Avoid red-linked categories**: Check spelling, case, and singular/plural form (`wiki_lookup.py categories <Prefix>`). If you need a new category, write a `Category:<Name>` page stating what belongs there (and what does not) and link it to at least one parent category.
3. **Broad fallback categories** (when unsure of a narrow subcategory): `Category:Distribution`, `Category:Software`, `Category:Packaging`, `Category:Build Service`, `Category:Hardware`, `Category:Applications`, `Category:SDB:HOWTOs`.
4. **Linking to a category without adding the page to it**: Use a leading colon `[[:Category:SDB:HOWTOs|HOWTOs]]`.
5. **Sort keys**: Use `[[Category:Portals|{{PAGENAME}}]]` so prefixed pages sort by their topic name instead of `P`.
6. **Never `#REDIRECT` categories**: MediaWiki does not merge members from redirected category pages.
7. **Avoid template-hidden categorization**: Only official maintenance/stub templates (`{{Expand}}`, `{{Obsolete}}`, etc.) should add `[[Category:...]]` via `<includeonly>`.
8. **Check with `openSUSE:Wiki team`** before mass renames or structural changes affecting many pages.

## Writing a `Category:<Name>` Description Page

Example modeled on live `Category:SDB`:

```wikitext
Articles covering networking configuration and troubleshooting on openSUSE.
For step-by-step workarounds and bug fixes, use [[:Category:SDB:Networking]] instead.

[[Category:Distribution]]
```

## `CategoryTree` Extension (`Help:CategoryTree`)

Installed on `en.opensuse.org` for interactive expandable category hierarchies:

```wikitext
<!-- Show subcategories only (default) -->
<categorytree>SDB</categorytree>

<!-- Show subcategories and member pages, expanded 1 level -->
<categorytree mode="pages" depth="1">Hardware</categorytree>

<!-- Compact inline tree without root header -->
<categorytree mode="categories" hideroot="on">Portals</categorytree>
```

Common verified attributes: `mode` (`categories`, `pages`, `all`), `depth` (`0` to `2`), `hideroot` (`on`/`off`), `showcount` (`on`/`off`).

## `DynamicPageList` Extension

Installed on `en.opensuse.org` (`DynamicPageList` Wikimedia variant) to replace stale hand-maintained article lists on portals and index pages:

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

- `[[Special:UncategorizedPages]]`: articles missing categories
- `[[Special:UncategorizedCategories]]`: orphan categories needing parent categories
- `[[Special:UncategorizedFiles]]`: uploaded files lacking categories
- `[[Special:UnusedCategories]]`: empty categories to clean up or populate
- `[[Special:MostLinkedCategories]]`: crowded categories ready for subcategorization
