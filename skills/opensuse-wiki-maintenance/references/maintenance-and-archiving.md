# openSUSE Wiki Maintenance, Archiving & Release Updates

Distilled from live `Help:Maintenance`, `Help:Archiving articles`, `Help:Page validation`, `Help:Version related jobs`, and verified maintenance templates on `en.opensuse.org`.

## Verified Maintenance Banners (Top of Page)

| Template | Syntax | When to Use |
| :--- | :--- | :--- |
| **`Cleanup`** | `{{Cleanup}}` or `{{Cleanup\|Reason}}` | Article violates `Help:Style` (headings, structure, tone, formatting) and needs rework. |
| **`Expand`** | `{{Expand}}` | Stub or incomplete article; auto-categorizes in `Category:Pages that need expanding`. |
| **`Update`** | `{{Update\|Leap 16.0}}` | Article targets an older openSUSE release and needs testing or updating on a newer release. |
| **`Obsolete`** | `{{Obsolete}}` or `{{Obsolete\|15.4}}` | Article or section is no longer relevant; auto-categorizes in `Category:Pages that are obsolete`. Explain context on the Talk page. |
| **`Merge`** | `{{Merge\|Target article}}` | Duplicate coverage that should be folded into another page. |
| **`Delete`** | `{{Delete\|Reason}}` | Spam, broken test page, or superseded duplicate slated for admin deletion. |

## Archiving Policy (`Help:Archiving articles`)

Use namespace `104` (`Archive:<Title>`) and `[[Category:Archive]]` **only** for:
1. Release-bound pages that keep a fixed title across major rewrites (e.g., `Product highlights` archived to `Archive:Product highlights 15.x`).
2. Retired pages with lasting historical value to the community.

Do not archive routine edits or minor revisions; MediaWiki's revision history already tracks those automatically.

## Page Validation / Revision Control (`Help:Page validation`)

`en.opensuse.org` uses revision review (`FlaggedRevs` workflow) on six namespaces:
- `Main` (`0`)
- `File` (`6`)
- `Template` (`10`)
- `Help` (`12`)
- `SDB` (`100`)
- `Portal` (`102`)

Validated revisions stay pinned even if included templates or overwritten images change later. Write clear, factual edit summaries so Reviewers on `openSUSE:Wiki team` can approve edits quickly.

## Release-Cycle Wiki Jobs (`Help:Version related jobs`)

When a new openSUSE release ships (such as Leap 16.0):
1. Create or update the release `Portal:<Version>` and release-specific installation guides.
2. Point canonical redirect pages (`SDB:DVD installation`, `SDB:Live CD installation`) at the newest release guide so every link pointing to the redirect updates in one edit.
3. Refresh `Portal:Installation` download links and update `{{Knowledge}}` boxes on verified `SDB:` guides.

## Legacy-to-Modern Modernization Checklist

When updating an older openSUSE Wiki page (outside `Archive:`):

| Legacy Pattern | Modern openSUSE Replacement |
| :--- | :--- |
| `rc<service> restart` / `service ...` / `chkconfig` | `systemctl restart <unit>` / `systemctl enable --now <unit>` |
| `SuSEfirewall2` | `firewalld` (`firewall-cmd --permanent --add-service=... && firewall-cmd --reload`) |
| `ifconfig` / `route` / `netstat` | `ip addr`, `ip route`, `ss -tulnp`, `nmcli` |
| `YaST2` only (no CLI alternative) | Keep YaST note for Leap 15.6 where relevant; add CLI and Cockpit/Agama/Myrlyn notes for Leap 16.0 and Tumbleweed |
| Bare `zypper install` presented as universal | Add `transactional-update pkg install` + reboot (or Flatpak) subsection for MicroOS, Aeon, and Kalpa |
| `SuSE Linux` / `OpenSUSE` / `openSuSE` | `openSUSE` |
| `/dev/sda` in `dd`/`fdisk`/`mkfs` examples | `/dev/sdX` + `{{Warning\|...}}` |
