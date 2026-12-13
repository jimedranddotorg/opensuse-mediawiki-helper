---
name: opensuse-wiki-categories
description: Design, audit, and automate category hierarchies on openSUSE Wiki (en.opensuse.org) using MediaWiki categories, CategoryTree, and DynamicPageList. Use when categorizing articles, creating Category:* description pages, building <categorytree> or <DynamicPageList> indexes, fixing red-linked or uncategorized pages, or reorganizing subcategories.
---

# openSUSE Wiki Categories, `CategoryTree` & `DynamicPageList`

Organize and automate openSUSE Wiki navigation using verified `Category:` conventions (`Help:Category`), the installed **`CategoryTree`** extension (`Help:CategoryTree`), and **`DynamicPageList`** on `en.opensuse.org`.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Check existing categories before inventing new ones**:
   - Query `en.opensuse.org/api.php` via `wiki_lookup.py` to prevent case, singular/plural, or synonym duplicates:
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "<Prefix>"`
   - Never add a red-linked category to an article without either selecting an existing equivalent or authoring the `Category:<Name>` description page alongside it.
   - *Completion criterion*: Exact existing category names verified (or new category page explicitly planned with parent category).

2. **Consult [`references/categories-and-dpl.md`](references/categories-and-dpl.md)**:
   - Follow `Help:Category` rules: one `[[Category:...]]` per line at the bottom of the page, no `#REDIRECT` on categories, no hidden content-categorization inside custom non-maintenance templates, and consult `openSUSE:Wiki team` before mass category renames.
   - Use `<categorytree>` for expandable subcategory trees and `<DynamicPageList>` for auto-updated article lists on portals and overview pages instead of fragile manual indexes.
   - *Completion criterion*: Category assignments, description pages, or dynamic index markup comply with `Help:Category`.

3. **Deliver verified category markup & edit summary**:
   - When creating a new `Category:<Name>` page, include a clear top explanation of what belongs (and does not belong) in the category plus one or more verified parent `[[Category:...]]` lines.
   - Include a concise MediaWiki edit summary.
   - *Completion criterion*: Zero red-linked categories, valid `<categorytree>` / `<DynamicPageList>` parameters, and edit summary provided.
