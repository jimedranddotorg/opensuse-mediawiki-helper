# Current openSUSE Distributions & Tooling

Keep openSUSE product names, update commands, and administration tools accurate across releases.

## Distribution Matrix

| Product | Model | Package / Update Command | Notes for Wiki Authors |
| :--- | :--- | :--- | :--- |
| **openSUSE Tumbleweed** | Rolling release (mutable root) | `sudo zypper dup` | Always instruct `zypper dup` (never `zypper up`) for full system upgrades on Tumbleweed. |
| **openSUSE Slowroll** | Slower-cadence rolling release | `sudo zypper dup` | Based on Tumbleweed with batched monthly version bumps and continuous security/bugfix updates. |
| **openSUSE Leap 15.6** | Fixed regular release (SLE 15 SP6 base) | `sudo zypper up` (updates) / `zypper --releasever=... dup` (release upgrade) | Ships with YaST installer and control center; mark tested version in `{{Knowledge}}` or `{{Version note}}`. |
| **openSUSE Leap 16.0** | Next-generation fixed release (SLFO / ALP-derived base) | `sudo zypper up` (or `transactional-update` on immutable variants) | Uses the **Agama** installer; note migration from legacy YaST modules to Cockpit, Agama, and Myrlyn where relevant. |
| **openSUSE MicroOS** | Atomic / immutable Btrfs OS (containers & servers) | `sudo transactional-update pkg install <pkg>` / `sudo transactional-update dup` | Root filesystem (`/`) is read-only; package changes take effect **after reboot**. Never instruct bare `zypper install` on `/` for MicroOS. |
| **openSUSE Aeon** | Immutable GNOME desktop (MicroOS base) | Flatpak (GUI apps), `distrobox` (CLI/dev), `transactional-update` (minimal base OS changes) | Recommend Flatpak and Distrobox first; discourage layering packages onto the host OS unless strictly needed. |
| **openSUSE Kalpa** | Immutable KDE Plasma desktop (MicroOS base) | Flatpak (GUI apps), `distrobox` (CLI/dev), `transactional-update` (base OS) | Same immutable workflow as Aeon, tailored for Plasma. |

## Tooling & Command Conventions

### Package Management (`zypper`)
- Refresh repos: `sudo zypper refresh` (`zypper ref`)
- Install packages (mutable systems): `{{Zypper|pkg1 pkg2}}` or `{{Usershell|command=sudo zypper install pkg1 pkg2}}`
- Search packages: `zypper search <term>` (`zypper se`)
- Package info: `zypper info <pkg>`
- Add repository: `sudo zypper addrepo -f <URL> <alias>` (`-f` enables auto-refresh)
- Vendor change caution: Explain `--allow-vendor-change` and `--from <repo>` explicitly when documenting Packman or OBS third-party repos, and add `{{Warning|...}}` where mixed repos can cause dependency conflicts.

### Immutable Systems (`transactional-update` & `snapper`)
- Base package install: `sudo transactional-update pkg install <pkg>` followed by `sudo systemctl reboot`.
- Shell inside a new snapshot: `sudo transactional-update shell`.
- Btrfs rollback: `sudo snapper list` and `sudo snapper rollback <number>` (also applies to default Btrfs Tumbleweed and Leap installs).
- Separate **Mutable (Tumbleweed / Slowroll / Leap)** steps from **Immutable (MicroOS / Aeon / Kalpa)** steps using clear subsections (`=== Tumbleweed and Leap ===` vs. `=== MicroOS, Aeon, and Kalpa ===`).

### OBS, `opi`, and Software Portals
- **Open Build Service (OBS)**: Spell out on first mention as `Open Build Service (OBS)`. Warn readers that `home:*` repositories are personal and unsupported; prefer official distribution repos or `devel:*` projects first, and put third-party OBS/Packman guides in `SDB:` rather than `Main`.
- **`opi` (OBS Package Installer)**: Useful in `SDB:` guides for codecs (`opi codecs`) or OBS lookups (`opi <package>`). Note clearly when `opi` enables third-party repositories such as Packman.
- **1-Click Install (`{{OCI|...}}`)**: Use only for verified `.ymp` URLs from `software.opensuse.org`, and always provide an equivalent `zypper` CLI command alongside it since `.ymp` does not work on headless servers or immutable variants.
- **Flatpak & Flathub**: Preferred for desktop apps on Aeon and Kalpa, and optional on Tumbleweed and Leap (`flatpak install flathub <app-id>`).

### Installers & System Administration (Agama, Cockpit, YaST, Myrlyn)
- **Agama**: Web/TUI/GUI installer used by Leap 16.0 and newer openSUSE images.
- **YaST / YaST2**: Present on Leap 15.6 and existing installs, while Leap 16.0 and Tumbleweed shift toward **Cockpit**, **Myrlyn** (Qt package management), and CLI tools (`nmcli`, `firewall-cmd`, `systemctl`, `zypper`).
- Include CLI steps in new `SDB:` guides so instructions stay valid across Leap 15.6, Leap 16.0, Tumbleweed, and MicroOS even as GUI tools evolve.
- Avoid obsolete pre-systemd commands (`rcntpd`, `SuSEfirewall2`, `ifconfig`, `chkconfig`) outside `Archive:` pages; use `systemctl`, `firewall-cmd`, and `ip` instead.
