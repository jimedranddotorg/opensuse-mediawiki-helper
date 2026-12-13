# openSUSE Wiki Namespaces & Official Page Types

Verified against `en.opensuse.org/api.php?action=query&meta=siteinfo&siprop=namespaces`, `Help:Namespace`, `Help:Portal`, `Help:Archiving articles`, `SDB:Howto`, and live `Template:*` boilerplates.

## Complete Namespace Map (`en.opensuse.org`)

| ID | Namespace | Talk Namespace | Purpose & Target Audience |
|---:|---|---|---|
| `0` | *(Main)* | `Talk` (1) | Current openSUSE distribution features, supported installation instructions, and application overview articles for end users. **Not** for troubleshooting or workarounds (use `SDB:`). |
| `2` | `User` | `User talk` (3) | Contributor profiles, personal notes, and draft staging (`User:<name>/Sandbox`) before publishing to a content namespace. |
| `4` | `openSUSE` | `openSUSE talk` (5) | Project governance, contributor teams, tools, guidelines, and community subprojects (e.g., `openSUSE:Wiki team`, `openSUSE:Guiding principles`). |
| `6` | `File` | `File talk` (7) | Uploaded screenshots, diagrams, icons, cheat sheets, and media assets. |
| `8` | `MediaWiki` | `MediaWiki talk` (9) | System interface messages (admin-managed). |
| `10` | `Template` | `Template talk` (11) | Reusable infoboxes, alerts, navbars, and article boilerplates (each documented via `/doc`). |
| `12` | `Help` | `Help talk` (13) | Wiki editing instructions, style guidelines, and documentation for wiki contributors. |
| `14` | `Category` | `Category talk` (15) | Topic grouping pages (top manual description + automatic member listing). Used by `CategoryTree` and `DynamicPageList`. |
| `100` | `SDB` | `SDB Talk` (101) | **Support Database**: HOWTOs, troubleshooting, bug workarounds, third-party/unsupported procedures, hardware/driver fixes (e.g., `SDB:NVIDIA drivers`). |
| `102` | `Portal` | `Portal Talk` (103) | Topic landing pages organized with Chameleon/Bootstrap `{{Card}}` boxes and modular subpages (`/Intro`, `/Topics`, `/News`, `/TODO`, `/Navigation`). |
| `104` | `Archive` | `Archive Talk` (105) | Historical snapshots of pages that undergo major release rewrites (e.g., old `Product highlights`) or retired content preserved for reference — **not** for routine version history (MediaWiki history handles that). |
| `106` | `HCL` | `HCL Talk` (107) | **Hardware Compatibility List**: Structured compatibility tables and reports for laptops, printers, Wi-Fi adapters, motherboards, scanners, webcams, etc. (e.g., `HCL:Laptops`, `HCL:Network (Wireless)`). |
| `110` | `Book` | `Book Talk` (111) | Structured multi-page book collections and compiled chapter indexes. |

> **Review process namespaces** (`Help:Namespace`): `Main`, `SDB`, `Portal`, `Help`, `Template`, and `File` are subject to wiki quality review (`Help:Page validation`).

---

## Namespace Decision Guide

- **Is it an official distribution feature, standard installation, or software overview?** → `Main` namespace (use `Template:Article` or `Template:Application`).
- **Is it troubleshooting, a workaround, a third-party driver/codec guide, or a step-by-step fix?** → `SDB:<Topic>` (use `Template:SDB article`).
- **Is it a topic hub linking articles, news, screenshots, and subpages?** → `Portal:<Topic>` (use `{{subst:Template:Portal}}`).
- **Is it a hardware compatibility matrix or device report?** → `HCL:<Device category>`.
- **Is it team/project process, meetings, roadmap, or contributor tooling?** → `openSUSE:<Topic>`.
- **Is it a retired version of a release-bound page worth preserving?** → `Archive:<Original title>`.
- **Is it a draft work-in-progress not ready for public search?** → `User:<YourUsername>/<Draft title>`.

---

## Official Page Skeletons (Verified from Live Templates)

### 1. SDB Support Article (`Template:SDB article` & `SDB:Howto`)
Per `SDB:Howto`, organize SDB pages using either **Situation → Procedure → See also** or **Symptom → Cause → Solution → See also**. Prefer showing the easiest GUI/standard method alongside the fastest CLI method in subsections.

```wikitext
{{SDB navbar}}
{{Knowledge|
* [[Portal:Tumbleweed|Tumbleweed]]
* [[Portal:15.6|Leap 15.6]]
|
* [[Related prerequisite page]]
|
* [[Related follow-up article]]
}}

Short one-sentence summary of the problem and scope.

== Situation ==
Describe the symptom, environment, or goal concisely.

----

== Procedure ==
=== Using the command line ===
Explain each step clearly and tell the user what to replace for placeholders such as <code>&lt;username&gt;</code> or <code>/dev/sdX</code>.

{{Usershell|command=sudo zypper install example-pkg}}

----

== See also ==
=== Related articles ===
* [[Related page]]

=== External links ===
* [https://doc.opensuse.org/ openSUSE Documentation]

[[Category:SDB:HOWTOs]]
```

### 2. General Article (`Template:Article`)
```wikitext
{{Intro|Concise summary of the topic, written as a standalone index description.}}

{{Knowledge|
* [[Portal:Tumbleweed|Tumbleweed]]
* [[Portal:15.6|Leap 15.6]]
|
* [[Prerequisite article]]
|
* [[Related article]]
}}

__TOC__

== Overview section ==
Content here (never title this first section "About" or "Introduction").

----

== Configuration ==
=== Subsection ===

----

== See also ==
=== Related articles ===
* [[Related page]]

=== External links ===
* [https://example.org/ Official website]

[[Category:Distribution]]
```

### 3. Application Page (`Template:Application`)
Uses `{{AppCard}}`, `{{AppStream}}`, and `{{Zypper}}`:

```wikitext
{{AppCard
|name=Application Name
|package=package-name
|icon=App-icon.png
|screenshot=App-screenshot.png
|description=Concise neutral summary of what the application does.
|developer=Upstream Developers
|license=GPL-3.0-or-later
}}

Brief overview paragraph.

* Key feature 1
* Key feature 2

== Installation ==

{{AppStream|org.example.App}}

{{Zypper|package-name}}

----

== Configuration ==

----

== Getting started ==

----

== Troubleshooting ==
=== Issue summary ===
Brief fix or link to an [[SDB:Example|SDB article]].

----

== Known issues ==
=== Unresolved issue ===
Description and Bugzilla reference via {{Bug|123456}}.

----

== See also ==
* [[Related page]]

----

== External links ==
* [https://example.org/ Official website]
* [https://example.org/docs Documentation]

[[Category:Applications]]
```

### 4. Portal Page (`Template:Portal` & `Help:Portal`)
Create a new portal by entering `{{subst:Template:Portal}}` on `Portal:<Topic>`, saving, and then filling in the modular subpages (`/Intro`, `/Topics`, `/News`, `/TODO`, `/Screenshots`, `/Navigation`) using Bootstrap 4.1 `.row` / `.col-md-8` / `.col-md-4` and `{{Card}}`:

```wikitext
<div class="row">
<div id="portal-left-column" class="col-md-8">
{{Card
|header='''Welcome to the {{PAGENAME}} Portal''' {{Edit button|{{FULLPAGENAME}}/Intro}}
|body={{:{{FULLPAGENAME}}/Intro}}
}}
{{Card
|header='''Topics''' {{Edit button|{{FULLPAGENAME}}/Topics}}
|body={{:{{FULLPAGENAME}}/Topics}}
}}
</div>
<div id="portal-right-column" class="col-md-4">
{{Card
|header='''Navigation''' {{Edit button|{{FULLPAGENAME}}/Navigation}}
|body={{:{{FULLPAGENAME}}/Navigation}}
}}
</div>
</div>

__NOTOC__ __NOEDITSECTION__

[[Category:Portals|{{PAGENAME}}]]
```

### 5. HCL Hardware Page (`HCL:`)
Use a clean `wikitable` or Bootstrap `table table-striped table-bordered` listing Vendor, Model, Interface/Chipset, openSUSE Release tested, Status (Working / Partial / Unsupported), Kernel/Driver notes, and relevant `{{Bug|...}}` or `[[SDB:...]]` links. End with `[[Category:Hardware]]` (note: `Category:HCL` does not exist on `en.opensuse.org`).

### 6. Project / Team Page (`openSUSE:`)
Often includes a team navbar (`{{Community navbar}}` or `{{Navbar}}`), `{{Intro}}`, `== Communication ==` with `=== Team members ===` (alphabetical `* {{User|Username}}`) and `=== Mailing list ===` (`{{Mailinglist|listname|Description}}`), plus `[[Category:openSUSE project]]` or a team-specific category.

### 7. Archiving an Old Article (`Help:Archiving articles`)
Move or copy outdated release-bound snapshots into `Archive:<Original title>` (e.g., `Archive:Product highlights 15.x`), add `{{Obsolete|<version>}}` if appropriate, and categorize under `[[Category:Archive]]`.
