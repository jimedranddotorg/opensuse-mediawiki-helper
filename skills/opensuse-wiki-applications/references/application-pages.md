# openSUSE Wiki Application Page Reference

Verified against live `Template:Application`, `Template:AppCard`, `Template:AppStream`, `Template:Zypper`, and `Template:OCI/doc` on `en.opensuse.org`.

## Verified `{{AppCard}}` Parameters

`{{AppCard}}` renders a right-floated Bootstrap card (`max-width:350px`) built on `{{Card}}`:

| Parameter | Required | Notes |
| :--- | :--- | :--- |
| `name` | Optional (defaults to `{{PAGENAME}}`) | Display name of the application. |
| `package` | Recommended | Primary openSUSE RPM package name (rendered in `<code>`). |
| `icon` | Optional | Uploaded wiki filename (e.g., `Firefox-icon.png`), rendered at `48x48px` with `link=`. Omit if not uploaded yet. |
| `screenshot` | Optional | Uploaded wiki filename, rendered at `350px`. Omit rather than inserting broken red file links. |
| `description` | Recommended | One plain, neutral sentence describing what the software does. |
| `developer` | Recommended | Upstream project or organization name. |
| `license` | Recommended | Clear SPDX license identifier (e.g., `GPL-2.0-or-later`, `MIT`, `MPL-2.0`). |

## Installation Templates & Conventions

- **`{{AppStream|<app-id>}}`**: Renders an AppStream install button (`link=appstream:<app-id>`). Get the exact ID from `/usr/share/appdata/` or `/usr/share/metainfo/` (filename without `.appdata.xml` or `.metainfo.xml`, such as `org.kde.kdenlive`).
- **`{{Zypper|<pkg1 pkg2>}}`**: Expands to `{{Usershell|sudo zypper install <pkg1 pkg2>}}`. When omitted, defaults to lowercase `{{PAGENAME}}`.
- **`{{OCI|https://software.opensuse.org/.../pkg.ymp}}`**: Optional 1-Click Install button for verified `.ymp` URLs. Always accompany with `{{Zypper|...}}` because `.ymp` does not work on headless servers or immutable systems.
- **Immutable openSUSE desktops (`Aeon`, `Kalpa`)**: Provide a Flatpak command (`{{Usershell|command=flatpak install flathub org.example.App}}`) under `=== Flatpak (Aeon and Kalpa) ===` rather than instructing `transactional-update` for GUI desktop apps.

## Complete Application Page Skeleton

```wikitext
{{AppCard
|name=ExampleApp
|package=exampleapp
|description=Open-source tool for doing X on Linux desktops.
|developer=ExampleApp Project
|license=GPL-2.0-or-later
}}

'''ExampleApp''' is a cross-platform tool for doing X.

* Key feature 1
* Key feature 2
* Key feature 3

== Installation ==
=== Tumbleweed and Leap ===
{{AppStream|org.example.ExampleApp}}

{{Zypper|exampleapp}}

=== Flatpak (Aeon and Kalpa) ===
{{Usershell|command=flatpak install flathub org.example.ExampleApp}}

----

== Configuration ==
Configuration files are stored in <code>/home/&lt;username&gt;/.config/exampleapp/</code>.

----

== Getting started ==
Brief first-run workflow.

----

== Troubleshooting ==
=== Common issue ===
Short fix or link to [[SDB:ExampleApp troubleshooting]].

----

== Known issues ==
=== Unresolved bug ===
Short description and openSUSE Bugzilla reference: {{Bug|123456}}.

----

== See also ==
* [[Related application or portal]]

----

== External links ==
* [https://example.org/ Official website]
* [https://example.org/docs Official documentation]

[[Category:Applications]]

{{IW}}
```
