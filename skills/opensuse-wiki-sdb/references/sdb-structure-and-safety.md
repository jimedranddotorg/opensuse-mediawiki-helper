# SDB Article Structure, Safety & Categorization

Distilled from live `SDB:Howto`, `Template:SDB article`, `Help:Style`, and `Category:SDB` on `en.opensuse.org`.

## Standard SDB Structures (`SDB:Howto`)

Use one of two official patterns:

### Pattern A: Task / HOWTO (`Situation → Procedure → See also`)
```wikitext
{{SDB navbar}}
{{Knowledge|
* [[Portal:Tumbleweed|Tumbleweed]]
* [[Portal:15.6|Leap 15.6]]
* [[Portal:MicroOS|MicroOS]]
|
* [[Prerequisite article]]
|
* [[Related article]]
}}

One-sentence scope summary stating what this guide solves.

== Situation ==
Describe the task, setup, or environment concisely.

----

== Procedure ==
=== Tumbleweed and Leap ===
{{Zypper|example-pkg}}

{{Usershell|command=sudo systemctl enable --now example.service}}

=== MicroOS, Aeon, and Kalpa ===
On immutable openSUSE systems, install base packages inside a transactional snapshot and reboot:

{{Rootshell|command=transactional-update pkg install example-pkg}}
{{Rootshell|command=systemctl reboot}}

----

== See also ==
=== Related articles ===
* [[Related page]]

=== External links ===
* [https://doc.opensuse.org/ openSUSE Documentation]

[[Category:SDB:HOWTOs]]
```

### Pattern B: Troubleshooting (`Symptom → Cause → Solution → See also`)
```wikitext
{{SDB navbar}}
{{Knowledge|
* [[Portal:Tumbleweed|Tumbleweed]]
* [[Portal:15.6|Leap 15.6]]
|
* [[SDB:System logs|System logs]]
|
* [[Related SDB article]]
}}

== Symptom ==
Exact error message or observable failure.

----

== Cause ==
Concise explanation of why the failure happens.

----

== Solution ==
=== Quick workaround ===
=== Permanent fix ===

----

== See also ==
=== Related articles ===
* [[Related page]]

[[Category:SDB:HOWTOs]]
```

## Root-Command & Third-Party Repo Safety

- **Storage devices**: Always use `/dev/sdX` (capital `X`) or `/dev/nvmeXnY`, never `/dev/sda` or `/dev/nvme0n1`. Blind copy-paste must fail harmlessly with "No such file or directory".
- **User paths**: Use `<code>/home/&lt;username&gt;</code>` and remind the reader to substitute `<username>`.
- **Pipe escaping in shell templates**: Escape `|` as `{{!}}` inside `{{Usershell|...}}` and `{{Rootshell|...}}` (e.g., `{{Usershell|command=lspci -nn {{!}} grep -i vga}}`). For long pipelines or multi-line scripts, prefer `<syntaxhighlight lang="bash">`.
- **Destructive warnings**: Place `{{Warning|...}}` directly above any `dd`, `mkfs`, `fdisk`, `wipefs`, `rm -rf`, or partition/bootloader command.
- **Third-party OBS / Packman / `opi` disclaimer**: Explicitly note when a step adds an unsupported community or third-party repository (`home:*`, Packman, `opi codecs`) and mention `--allow-vendor-change` implications.
- **Modern CLI over deprecated commands**: Prefer `systemctl`, `journalctl`, `firewall-cmd`, `nmcli`, `ip`, `zypper`, and `transactional-update` over legacy `rc*`, `chkconfig`, `SuSEfirewall2`, and `ifconfig`.

## `Category:SDB` Taxonomy

Verify exact subcategory names via `wiki_lookup.py categories "SDB"` before adding. Common verified patterns:
- `[[Category:SDB:HOWTOs]]` — general how-to guides
- Topic subcategories (`[[Category:SDB:Networking]]`, `[[Category:SDB:Hardware]]`, `[[Category:SDB:Installation]]`, `[[Category:SDB:Audio and video]]`, etc. — always check live before using).
- `Category:SDB` itself is a parent container under `Category:Support` — place articles in specific `SDB:*` subcategories rather than dumping everything into `Category:SDB`.
