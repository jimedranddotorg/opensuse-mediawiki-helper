---
name: opensuse-wiki-hcl
description: Author and update Hardware Compatibility List (HCL:) pages and device compatibility tables on openSUSE Wiki (en.opensuse.org). Use when documenting laptops, wireless adapters, printers, scanners, webcams, motherboards, monitors, or RAID controllers under HCL:, gathering PCI/USB hardware IDs, or linking HCL rows to Bugzilla and SDB workarounds.
---

# openSUSE Hardware Compatibility List (`HCL:`)

Document hardware compatibility reports and maintain device tables in the **`HCL:`** namespace (namespace ID `106`) on `en.opensuse.org`.

## Steps

1. **Locate the existing `HCL:` page first.**
   Most device classes already have dedicated index pages (`HCL:Laptops`, `HCL:Network (Wireless)`, `HCL:Printers`, `HCL:Scanners`, `HCL:Web cameras`, `HCL:Motherboards`, `HCL:Monitors`, `HCL:Keyboards`, `HCL:RAID`, `HCL:Digital cameras`, `HCL:TV`). Inspect the live page before drafting:
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py search "<device type>" --namespace 106`
   - `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py page "HCL:<Page>"`

2. **Match existing table columns and collect concrete hardware IDs.**
   Read [`references/hcl-conventions.md`](references/hcl-conventions.md). Reuse the page's navigation templates (`{{Navigation_Hardware}}`, `{{Navigation_Laptops}}`, etc.) and record exact identifiers (`lspci -nn`, `lsusb`, `uname -r`, openSUSE release, kernel module, firmware package). Never guess PCI/USB IDs or Bugzilla numbers; mark unknown fields for the hardware owner to fill in.

3. **Draft the `HCL:` entry or table.**
   - Name the tested openSUSE release (`Tumbleweed`, `Leap 15.6`, `Leap 16.0`, `MicroOS`) and kernel version whenever driver support depends on a recent kernel or firmware update.
   - Note regional hardware revisions if a laptop or adapter ships with different Wi-Fi or GPU chipsets under the same model name.
   - Link defects with `{{Bug|number}}` and setup workarounds with `[[SDB:...]]` instead of stuffing long troubleshooting guides into a table cell.
   - Categorize under verified hardware categories such as `[[Category:Hardware]]` (`Category:HCL` does not exist on `en.opensuse.org`; check subcategories via `wiki_lookup.py categories`).
   - Ship the finished wikitext with a short MediaWiki edit summary.
