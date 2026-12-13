---
name: opensuse-wiki-maintenance
description: Maintain, review, modernize, tag, and archive openSUSE Wiki articles on en.opensuse.org. Use when applying maintenance banners ({{Cleanup}}, {{Expand}}, {{Update}}, {{Obsolete}}, {{Merge}}, {{Delete}}), archiving outdated release docs into Archive:, handling FlaggedRevs page validation, updating legacy YaST/pre-systemd guides for Leap 16.0/Tumbleweed/MicroOS, or running release-cycle wiki jobs.
---

# openSUSE Wiki Maintenance, Archiving & Release Updates

Keep **openSUSE Wiki** articles accurate across releases following `Help:Maintenance`, `Help:Archiving articles`, `Help:Version related jobs`, and `Help:Page validation` on `en.opensuse.org`.

## Steps

1. **Fetch the live page before changing or tagging it.**
   Inspect the current wikitext first:
   `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "<Title>"`
   Keep in mind that `Main`, `SDB`, `Portal`, `Help`, `Template`, and `File` use revision review (`Help:Page validation`), so edits become the public default after a Reviewer approves them.

2. **Pick the right maintenance action.**
   Read [`references/maintenance-and-archiving.md`](references/maintenance-and-archiving.md):
   - **Fix directly** whenever you can verify current commands and versions (better than leaving drive-by tags).
   - **Tag at the top of the page** with verified banners (`{{Cleanup|Reason}}`, `{{Expand}}`, `{{Update|16.0}}`, `{{Obsolete|15.4}}`, `{{Merge|Target}}`, `{{Delete|Reason}}`) when review or discussion is needed.
   - **Archive** to `Archive:<Original title>` with `[[Category:Archive]]` only for release-bound pages undergoing major rewrites (such as `Product highlights`) or historically notable retired pages; routine history already lives in MediaWiki revisions.
   - **Update release redirects** (`Help:Version related jobs`): point stable redirects like `SDB:DVD installation` and `SDB:Live CD installation` at the newest release article so all inbound links update in one edit.

3. **Modernize legacy technical content cleanly.**
   Replace pre-systemd and deprecated commands (`rc*`, `chkconfig`, `SuSEfirewall2`, `ifconfig`) with current tools (`systemctl`, `firewall-cmd`, `nmcli`/`ip`, `zypper`, `transactional-update`, `Agama`/`Cockpit`/`Myrlyn`) outside `Archive:` snapshots. Update `{{Knowledge}}` versions, strip stale `{{Update}}` / `{{Cleanup}}` tags once resolved, lint the result, and provide an explicit MediaWiki edit summary (plus a Talk-page note for `{{Obsolete}}`, `{{Merge}}`, or `{{Delete}}`).
