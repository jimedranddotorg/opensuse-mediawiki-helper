---
name: opensuse-wiki-categories
description: Design, audit, and automate category hierarchies on openSUSE Wiki (en.opensuse.org) using MediaWiki categories, CategoryTree, and DynamicPageList. Use when categorizing articles, creating Category:* description pages, building <categorytree> or <DynamicPageList> indexes, fixing red-linked or uncategorized pages, or reorganizing subcategories.
---

# openSUSE Wiki Categories, `CategoryTree` & `DynamicPageList`

Organize and automate openSUSE Wiki navigation using verified `Category:` rules (`Help:Category`), **`CategoryTree`** (`Help:CategoryTree`), and **`DynamicPageList`** on `en.opensuse.org`.

## Steps

1. **Check existing categories before inventing new ones.**
   Query `en.opensuse.org/api.php` via `wiki_lookup.py` to avoid case, singular/plural, or synonym duplicates:
   `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "<Prefix>"`
   Do not add a red-linked category to an article unless you also author its `Category:<Name>` description page.

2. **Follow `Help:Category` and dynamic listing rules.**
   Read [`references/categories-and-dpl.md`](references/categories-and-dpl.md):
   - Put `[[Category:...]]` lines at the bottom of the page, one per line.
   - Never `#REDIRECT` a category page, and avoid hiding regular article categories inside custom templates.
   - Use `<categorytree>` for expandable subcategory trees and `<DynamicPageList>` for auto-updated article indexes on portals instead of manual lists.
   - Check with `openSUSE:Wiki team` before mass category renames.

3. **Deliver verified category markup and an edit summary.**
   When proposing a new `Category:<Name>` page, include a short description stating what belongs (and does not belong) in the category, add one or more verified parent `[[Category:...]]` lines, and include a one-line MediaWiki edit summary.
