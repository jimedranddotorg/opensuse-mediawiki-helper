# openSUSE `HCL:` Conventions & Hardware Report Format

Verified against live `HCL:Laptops`, `Help:Namespace`, and `en.opensuse.org` `HCL:` search results.

## Established `HCL:` Pages on `en.opensuse.org`

Check existing pages in namespace `106` before creating new ones:
- `HCL:Laptops` (uses `{{Navigation_Hardware}}`, `{{Navigation_Laptops}}`, `[[Category:Hardware]]`)
- `HCL:Network (Wireless)`
- `HCL:Printers`
- `HCL:Scanners`
- `HCL:Web cameras`
- `HCL:Motherboards`
- `HCL:Monitors`
- `HCL:Keyboards`
- `HCL:RAID`
- `HCL:Digital cameras`
- `HCL:TV`

## Recommended Hardware Identification Commands

When guiding contributors to gather accurate hardware specs for an `HCL:` entry, use safe non-root commands:

```wikitext
{{Usershell|command=lspci -nn}}
{{Usershell|command=lsusb}}
{{Usershell|command=uname -r}}
```

Capture:
1. **Vendor & Exact Model** (note regional SKU differences if relevant, e.g., Wi-Fi card or GPU variant).
2. **PCI / USB ID** (e.g., `8086:2725`, `046d:0825`) so users can match chipsets even under rebranded names.
3. **openSUSE Release & Kernel** (e.g., `Tumbleweed (kernel 6.12)`, `Leap 15.6`).
4. **Compatibility Status**: `Working` (out of the box), `Partial` (needs configuration or has minor limitations), or `Unsupported`.
5. **Driver / Firmware & Notes**: Kernel module (`iwlwifi`, `amdgpu`, `usblp`), required firmware package (`kernel-firmware-*`), `{{Bug|number}}`, and `[[SDB:...]]` workaround link.

## Standard `HCL:` Compatibility Table Skeleton

```wikitext
{{Navigation_Hardware}}

== Supported devices ==
{| class="table table-striped table-bordered"
|- class="thead-light"
! Vendor !! Model !! Chipset / PCI or USB ID !! openSUSE Release !! Status !! Driver & Notes
|-
| ExampleCorp || Model X1 || <code>8086:2725</code> || Tumbleweed, Leap 15.6 || Working || Works out of the box with <code>iwlwifi</code> and <code>kernel-firmware-iwlwifi</code>.
|-
| ExampleCorp || Model Y2 || <code>10ec:c821</code> || Leap 15.6 || Partial || Bluetooth requires firmware update; see [[SDB:Example workaround]] and {{Bug|123456}}.
|}

----

== See also ==
* [[SDB:Hardware|Hardware SDB guides]]

[[Category:Hardware]]
```

## Categorization Note
- `Category:HCL` does **not** exist on `en.opensuse.org`. Use `[[Category:Hardware]]` and verify any device-specific subcategory with `python3 ../opensuse-wiki-writing/scripts/wiki_lookup.py categories "Hardware"`.
