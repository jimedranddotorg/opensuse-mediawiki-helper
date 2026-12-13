---
name: opensuse-wiki-maintenance
description: Maintain, review, modernize, tag, and archive openSUSE Wiki articles on en.opensuse.org. Use when applying maintenance banners ({{Cleanup}}, {{Expand}}, {{Update}}, {{Obsolete}}, {{Merge}}, {{Delete}}), archiving outdated release docs into Archive:, handling FlaggedRevs page validation, updating legacy YaST/pre-systemd guides for Leap 16.0/Tumbleweed/MicroOS, or running release-cycle wiki jobs.
---

# openSUSE Wiki Maintenance, Archiving & Release Updates

Keep **openSUSE Wiki** documentation accurate across release cycles following `Help:Maintenance`, `Help:Archiving articles`, `Help:Version related jobs`, and `Help:Page validation` on `en.opensuse.org`.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Fetch the existing page and inspect its current state**:
   - Inspect live wikitext before tagging or rewriting:
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<Title>"`
   - Check whether the page sits in a review-controlled namespace (`Main`, `SDB`, `Portal`, `Help`, `Template`, `File` — per `Help:Page validation`, edits become public default revisions after review by an Editor/Reviewer).
   - *Completion criterion*: Live page source reviewed; exact issues (outdated versions, deprecated commands, style violations, duplication, or retirement) identified.

2. **Choose the right maintenance action** (consult [`references/maintenance-and-archiving.md`](references/maintenance-and-archiving.md)):
   - **Fix directly** when you can verify updated commands/facts (preferred over leaving drive-by tags).
   - **Tag at top of page** using verified banners (`{{Cleanup|Reason}}`, `{{Expand}}`, `{{Update|16.0}}`, `{{Obsolete|15.4}}`, `{{Merge|Target}}`, `{{Delete|Reason}}`) when contributor review or discussion is required.
   - **Archive** into `Archive:<Original title>` + `[[Category:Archive]]` **only** for release-bound pages undergoing major rewrites (e.g., `Product highlights`) or historically significant retired docs — never for routine edit history.
   - **Release-cycle redirect updates** (`Help:Version related jobs`): keep stable redirect pages (such as `SDB:DVD installation`, `SDB:Live CD installation`) pointing to the newest release guide so all inbound links update in one edit.
   - *Completion criterion*: Action matches `Help:Maintenance` / `Help:Archiving articles` criteria with clear Talk-page or edit-summary rationale.

3. **Modernize legacy technical content cleanly**:
   - Replace pre-systemd and legacy SUSE commands (`rc*`, `chkconfig`, `SuSEfirewall2`, `ifconfig`, old `zypper` syntax) with modern equivalents (`systemctl`, `firewall-cmd`, `nmcli`/`ip`, current `zypper`, `transactional-update`, `Agama`/`Cockpit`/`Myrlyn`) unless preserving an `Archive:` snapshot.
   - Update `{{Knowledge}}` tested versions and remove stale `{{Update}}` / `{{Cleanup}}` banners once fixed.
   - *Completion criterion*: Updated wikitext lints cleanly and ships with an explicit MediaWiki edit summary (and Talk-page note for `{{Obsolete}}` / `{{Merge}}` / `{{Delete}}`).
