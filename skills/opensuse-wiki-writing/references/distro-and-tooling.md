# Current openSUSE Distributions & Tooling Conventions

Use accurate, current openSUSE product names, update commands, and tooling guidance when authoring wiki documentation.

## Distribution Matrix

| Product | Model | Package / Update Command | Notes for Wiki Authors |
| :--- | :--- | :--- | :--- |
| **openSUSE Tumbleweed** | Rolling release (mutable root) | `sudo zypper dup` | **Always** instruct `zypper dup` (never `zypper up`) for full system upgrades on Tumbleweed. |
| **openSUSE Slowroll** | Slower-cadence rolling release | `sudo zypper dup` | Based on Tumbleweed with batched monthly version bumps and continuous security/bugfix updates. |
| **openSUSE Leap 15.6** | Fixed regular release (SLE 15 SP6 base) | `sudo zypper up` (maintenance) / `zypper --releasever=... dup` (release upgrade) | Uses traditional YaST installer & control center; clarify version in `{{Knowledge}}` or `{{Version note}}`. |
| **openSUSE Leap 16.0** | Next-generation fixed release (SLFO / ALP-derived base) | `sudo zypper up` (or `transactional-update` on immutable variants) | Uses **Agama** installer; note migration from legacy YaST modules to Cockpit / Agama / Myrlyn where applicable. |
| **openSUSE MicroOS** | Atomic / immutable Btrfs OS (containers & servers) | `sudo transactional-update pkg install <pkg>` / `sudo transactional-update dup` | Root filesystem (`/`) is read-only; package changes take effect **after reboot**. Never instruct bare `zypper install` on `/` for MicroOS. |
| **openSUSE Aeon** | Immutable GNOME desktop (MicroOS base) | Flatpak (GUI apps), `distrobox` (CLI/dev), `transactional-update` (base OS, minimal) | Encourage Flatpak + Distrobox first; discourage layering packages on the host OS unless strictly required. |
| **openSUSE Kalpa** | Immutable KDE Plasma desktop (MicroOS base) | Flatpak (GUI apps), `distrobox` (CLI/dev), `transactional-update` (base OS) | Same immutable guidance as Aeon, tailored for Plasma. |

## Tooling & Ecosystem Conventions

### Package Management (`zypper`)
- Refresh repos: `sudo zypper refresh` (`zypper ref`)
- Install packages (mutable systems): `{{Zypper|pkg1 pkg2}}` or `{{Usershell|command=sudo zypper install pkg1 pkg2}}`
- Search packages: `zypper search <term>` (`zypper se`)
- Package info: `zypper info <pkg>`
- Add repository: `sudo zypper addrepo <URL> <alias>` (`zypper ar -f <URL> <alias>` with auto-refresh `-f`)
- Vendor change caution: Explain `--allow-vendor-change` / `--from <repo>` explicitly when documenting Packman or OBS third-party repos, and pair with `{{Warning|...}}` if mixing repositories can cause dependency conflicts.

### Immutable Systems (`transactional-update` & `snapper`)
- Installing base packages: `sudo transactional-update pkg install <pkg>` followed by `sudo systemctl reboot`.
- Opening a shell inside a new snapshot: `sudo transactional-update shell`.
- Rollback on Btrfs: `sudo snapper list` and `sudo snapper rollback <number>` (also applies to default Btrfs Tumbleweed/Leap installations!).
- Always clearly separate **Mutable (Tumbleweed / Slowroll / Leap)** steps from **Immutable (MicroOS / Aeon / Kalpa)** steps using subsections (`=== Tumbleweed and Leap ===` vs. `=== MicroOS, Aeon, and Kalpa ===`).

### OBS, `opi`, and Software Portals
- **Open Build Service (OBS)**: Spell out on first mention as `Open Build Service (OBS)`. Remind readers that `home:*` repositories are personal, community-maintained, and unsupported — prefer official distribution repos or `devel:*` projects first, and place third-party OBS/Packman guides in the `SDB:` namespace rather than `Main`.
- **`opi` (OBS Package Installer)**: Useful in `SDB:` guides for codecs (`opi codecs`) or searching OBS (`opi <package>`). Always warn users that `opi` may enable third-party repositories (e.g., Packman).
- **1-Click Install (`{{OCI|...}}`)**: Only use for verified `.ymp` URLs from `software.opensuse.org`; always provide an equivalent `zypper` CLI command alongside it since 1-Click Install is not supported on all variants (e.g., MicroOS/Aeon).
- **Flatpak & Flathub**: Recommended for desktop applications on Aeon/Kalpa and optional on Tumbleweed/Leap (`flatpak install flathub <app-id>`).

### Installer & System Administration (Agama, Cockpit, YaST, Myrlyn)
- **Agama**: Modern web/TUI/GUI installer used by Leap 16.0 and newer openSUSE images.
- **YaST / YaST2**: Still present on Leap 15.6 and existing installations, but transitioning in Leap 16.0 / Tumbleweed toward **Cockpit** (system administration), **Myrlyn** (Qt software management), and CLI tools (`nmcli`, `firewall-cmd`, `systemctl`, `zypper`).
- When writing new `SDB:` articles, always include CLI instructions (`systemctl`, `firewall-cmd`, `nmcli`, `zypper`) so the guide remains valid across Leap 15.6, Leap 16.0, Tumbleweed, and MicroOS regardless of GUI administration tool changes.
- Avoid obsolete commands from pre-systemd eras (`rcntpd`, `SuSEfirewall2`, `ifconfig`, `chkconfig`) unless documenting an `Archive:` page — use `systemctl`, `firewall-cmd`, and `ip` instead.
