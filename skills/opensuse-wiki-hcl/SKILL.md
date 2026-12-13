---
name: opensuse-wiki-hcl
description: Author and update Hardware Compatibility List (HCL:) pages and device compatibility tables on openSUSE Wiki (en.opensuse.org). Use when documenting laptops, wireless adapters, printers, scanners, webcams, motherboards, monitors, or RAID controllers under HCL:, gathering PCI/USB hardware IDs, or linking HCL rows to Bugzilla and SDB workarounds.
---

# openSUSE Hardware Compatibility List (`HCL:`)

Document hardware compatibility reports and maintain structured device matrices in the **`HCL:`** namespace (namespace ID `106`) on `en.opensuse.org`.

## Workflow & Completion Criteria

Follow these steps in order:

1. **Locate the existing `HCL:` category page**:
   - Search the `HCL:` namespace before creating a new page — most hardware classes already have dedicated index pages (`HCL:Laptops`, `HCL:Network (Wireless)`, `HCL:Printers`, `HCL:Scanners`, `HCL:Web cameras`, `HCL:Motherboards`, `HCL:Monitors`, `HCL:Keyboards`, `HCL:RAID`, `HCL:Digital cameras`, `HCL:TV`):
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<device type>" --namespace 106`
     `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "HCL:<Page>"`
   - *Completion criterion*: Target `HCL:` page (or vendor subpage) and its existing table schema are inspected.

2. **Consult [`references/hcl-conventions.md`](references/hcl-conventions.md)**:
   - Match the existing page's navigation templates (`{{Navigation_Hardware}}`, `{{Navigation_Laptops}}`, etc.) and table column layout.
   - Collect unambiguous hardware identifiers (`lspci -nn`, `lsusb`, `uname -r`, openSUSE release, driver/kernel module, firmware package).
   - *Completion criterion*: Hardware IDs, openSUSE release, kernel/driver, and compatibility status are structured cleanly.

3. **Draft the `HCL:` entry or page**:
   - State exact openSUSE version (`Tumbleweed`, `Leap 15.6`, `Leap 16.0`, `MicroOS`) and kernel version if behavior depends on a recent kernel or firmware update.
   - Note regional hardware revisions if a laptop/device model ships with varying Wi-Fi or GPU chipsets.
   - Link known defects with `{{Bug|number}}` and setup workarounds with `[[SDB:...]]` rather than pasting long troubleshooting tutorials directly into an `HCL:` table cell.
   - Categorize under verified hardware categories such as `[[Category:Hardware]]` (note: `Category:HCL` does **not** exist on `en.opensuse.org` — verify subcategories via `wiki_lookup.py categories`).
   - *Completion criterion*: Clean wikitext table/page matching target `HCL:` schema, verified category, and concise MediaWiki edit summary.
