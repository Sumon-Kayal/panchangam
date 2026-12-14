<div align="center">

<img src="data/icons/hicolor/scalable/apps/org.mint.calendar.ce.svg" width="128" height="128" alt="Panchangam">

# Panchangam

Formerly Mint Calendar CE. The Debian package (`mint-calendar-ce`) and application ID (`org.mint.calendar.ce`) remain unchanged.

**v1.5**

[![CodeQL](https://github.com/Sumon-Kayal/mint-calendar-ce/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Sumon-Kayal/mint-calendar-ce/actions/workflows/codeql.yml)
<img src="https://raw.githubusercontent.com/Sumon-Kayal/mint-calendar-ce/main/Screenshots/month-view.png" width="922" alt="Panchangam">

Based on GNOME Calendar 51.0, with Linux Mint's compatibility patch and a maintenance focus on the Mint 22 LTS family. The 51.0 port passed Noble package and sanitizer CI at `c0b2eba`; later changes require fresh CI and real Mint desktop validation.

</div>

A community-maintained, Linux Mint-flavored fork of [GNOME Calendar](https://apps.gnome.org/Calendar/),
distributed independently — not an official Linux Mint or GNOME project.

> **Status:** v1.5 — unreleased (Noble baseline validated; latest candidate and Mint desktop testing pending)
> **Target:** Linux Mint 22.x (Ubuntu 24.04 Noble base)
> **Package:** Native `.deb`

## Project scope and maintenance

Panchangam serves users remaining on Linux Mint 22.x as the Mint team develops its newer calendar, Clockenstein. The project focuses on security, stability and compatible backports rather than chasing each new GNOME release. Mint 22.x is supported upstream until April 2029; Panchangam maintenance is best-effort, not a guaranteed support contract. See [SUPPORT.md](SUPPORT.md) for the supported releases, exclusions and lifecycle policy.

## How this compares

|                                  | Linux Mint's `gnome-calendar` | GNOME Calendar (stock) | Panchangam                                                                         |
| -------------------------------- | ----------------------------- | ---------------------- | ---------------------------------------------------------------------------------------- |
| Based on                         | GNOME Calendar 48             | GNOME Calendar 50      | GNOME Calendar 51                                                                        |
| Linux Mint's compatibility patch | Yes                           | No                     | Yes                                                                                      |
| Branding                         | Stock GNOME                   | Stock GNOME            | Mint-branded, Mint-Y-Dark icon                                                           |
| Official Mint project            | Yes                           | —                       | No — independent/community                                                               |
| Where to get it                  | Mint's own repos              | GNOME / Flathub        | This project's [Releases page](https://github.com/Sumon-Kayal/mint-calendar-ce/releases) |

In short: Panchangam brings the newer GNOME Calendar 51 feature base to Linux Mint 22,
carries forward Linux Mint's compatibility work, and packages it independently under the Panchangam
name.

## What's new in v1.5

- Selected GNOME Calendar 51.0 fixes: remote iCalendar LF/CRLF recognition and regression tests, week-view zoom direction and preserving existing refresh settings.
- About dialog support link points to CE's issue tracker.
- GNOME Calendar 51.0 GListModel calendar engine, updated timeline/search, month/week/agenda rendering and event editor; new meeting-link and map location support.
- Import updated upstream translations and event-list tests; synchronize Panchangam-specific catalogue entries while preserving translator credits.
- Fix Blueprint closure return types, preserve the desktop view across narrow-window Agenda transitions, and match release artifact upload/download names.
- Port newer GTK/libadwaita UI and CSS syntax to the Noble dependency floor. Validation status is tracked in [UPSTREAM_PORT.md](UPSTREAM_PORT.md).

### Earlier v1.0 development work

- GNOME Calendar 50.0 feature base
- Linux Mint compatibility work carried forward
- Mint 22 / Ubuntu 24.04 compatibility port
- Independent native `.deb` packaging
- Independent application, D-Bus, GSettings, AppStream, and package identities
- Coexistence with the original Linux Mint `gnome-calendar` package
- Original Mint Calendar CE branding (renamed to Panchangam in v1.5)
- Preserved GNOME Calendar translations

See [CHANGELOG.md](CHANGELOG.md) for the complete history.

## Requirements

- Linux Mint 22.x
- Ubuntu 24.04 (Noble) base; standalone Ubuntu and other distributions are not supported release targets.
- GTK4 and libadwaita versions provided by Linux Mint 22 / Ubuntu 24.04
- Cinnamon is the primary desktop target. Its GTK3 desktop and GTK3 applications can coexist with Panchangam's GTK4/libadwaita interface. Installing Panchangam does not require migrating Cinnamon to GTK4 or installing GNOME Shell. A GTK3-only runtime is not supported; native GTK3 UI and theme parity are not claimed. Real Mint desktop integration still requires testing.

## Installing

Distributed as a `.deb`. Grab the latest from the
[Releases page](https://github.com/Sumon-Kayal/mint-calendar-ce/releases) and install it with:

```sh
sudo apt install ./mint-calendar-ce_*.deb
```

The v51.0 source has been adapted to build against Mint 22 / Ubuntu 24.04's own GTK4
and libadwaita stack directly — no PPA, container, or newer base is required. See
[BUILD.md](BUILD.md) for the compatibility work, dependency list, and build details.

The package is designed to coexist with Linux Mint's original `gnome-calendar` package.
Panchangam uses its own executable, application ID, desktop entry, D-Bus service,
GSettings schema, AppStream metadata, gettext domain, and private data directory, so it
does not intentionally replace or claim the original package's installed files.

All GitHub Actions jobs, including publishing, are pinned to Ubuntu 24.04 (Noble), the build base for Linux Mint 22.x. They verify the runner release before proceeding. CI checks co-installation with the Ubuntu distro calendar as a baseline; real Mint desktop testing is still required. Tagged releases include SHA-256 checksums. CodeQL and memory-sanitizer workflows provide additional analysis.

## Uninstalling

To remove Panchangam:

```sh
sudo apt remove mint-calendar-ce
```

Removing Panchangam does not intentionally remove Linux Mint's original
`gnome-calendar` package.

## Package coexistence

Panchangam is packaged as an independent application rather than as a replacement
for Linux Mint's `gnome-calendar`.

For example, both packages can be installed at the same time:

```sh
sudo apt install gnome-calendar
sudo apt install ./mint-calendar-ce_*.deb
```

Panchangam does not require the original GNOME Calendar package to be removed.

Its system-visible identities are kept separate:

| Component              | Panchangam               |
| ----------------------- | ------------------------------- |
| Package                | `mint-calendar-ce`             |
| Binary                 | `mint-calendar-ce`             |
| Application ID         | `org.mint.calendar.ce`         |
| Desktop entry          | `org.mint.calendar.ce.desktop` |
| D-Bus service          | `org.mint.calendar.ce.service` |
| GSettings schema       | `org.mint.calendar.ce`         |
| AppStream ID           | `org.mint.calendar.ce`         |
| Private data directory | `mint-calendar-ce`             |

The development search-provider path is `/org/mint/calendar/ce/Devel/SearchProvider`;
release builds use `/org/mint/calendar/ce/SearchProvider`.

This separation is intended to allow CE and the original GNOME Calendar package to remain
installed at the same time. Before a stable release, the generated `.deb` must be tested alongside Mint's distro package on a real Mint 22.x desktop. CI checks the Ubuntu Noble baseline but does not certify real Mint integration.

## Links

- Homepage: <https://github.com/Sumon-Kayal/mint-calendar-ce>
- Releases: <https://github.com/Sumon-Kayal/mint-calendar-ce/releases>
- Build guide: [BUILD.md](BUILD.md)
- Support and maintenance: [SUPPORT.md](SUPPORT.md)
- Changelog: [CHANGELOG.md](CHANGELOG.md)
- Development history: [DEVELOPMENT_HISTORY.md](DEVELOPMENT_HISTORY.md)
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Report an issue: <https://github.com/Sumon-Kayal/mint-calendar-ce/issues>
- Contact: <sumankayalsuman4@proton.me>

## Credits

Based on [GNOME Calendar](https://gitlab.gnome.org/GNOME/gnome-calendar), with
[Linux Mint's compatibility patch](https://gitlab.com/linuxmint/pins/mint/gnome-calendar) carried
forward. All credit for the underlying app goes to the GNOME Calendar authors and the Linux
Mint team.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) — including this fork's policy on AI-assisted
contributions.

## FAQ

**What is Panchangam?**
A community-maintained fork of GNOME Calendar for Linux Mint. It's based on GNOME Calendar's
v51.0 release, carries forward Linux Mint's own compatibility patch, and has
independent Mint-Y-Dark branding.

**Is this an official Linux Mint project?**
No. It's independent and community-maintained, not affiliated with or endorsed by the Linux
Mint team.

**How is this different from Mint's own `gnome-calendar` package, or from plain GNOME Calendar?**
See "How this compares" above — short version: it is based on the newer GNOME Calendar,
carries forward the Mint compatibility work, and is distributed under independent branding
and package identities. It is designed to install alongside Mint's original
`gnome-calendar` package.

**How do I install it?**
As a `.deb` from the [Releases page](https://github.com/Sumon-Kayal/mint-calendar-ce/releases) — see "Installing" above.

**Is there a Flatpak or Snap version?**
No. The project currently distributes as a native `.deb` only.

**Will this work on Linux Mint 22?**
That's the target platform. The compatibility work targets the GTK4 and libadwaita versions
provided by Mint 22 / Ubuntu 24.04. See [BUILD.md](BUILD.md) if you're building it yourself.

**Has this actually been built and tested?**
Commit `c0b2eba` passed the Noble package build, installation/startup/coexistence/removal smoke checks, Lintian and ASan/UBSan tests. Earlier commits also passed CodeQL. Fresh CI results must be checked for the current candidate.
The v1.5 release should also be tested on a real Linux Mint 22 installation with the original
`gnome-calendar` package installed, including validation that the generated `.deb` has no
filesystem conflicts, before publication.

**Why does it say v1.5 instead of matching GNOME Calendar's version number?**
It versions independently now, since it's its own distributed product rather than a straight
rebuild of upstream. The GNOME Calendar version it's based on is documented in "How this
compares" instead.

**Will it get updated when a new GNOME Calendar version comes out?**
Compatible fixes may be backported selectively. A newer GNOME release does not automatically trigger a rebase; the Noble dependency floor takes priority. See [SUPPORT.md](SUPPORT.md).

**Does CE support newer Mint releases or LMDE?**
No. The supported target is the Mint 22.x family on Noble. Mint 21.x and older, newer major releases, LMDE and standalone Ubuntu are outside the support scope.

**Can I contribute?**
Yes — see [CONTRIBUTING.md](CONTRIBUTING.md).

**Can I use AI tools for a contribution?**
Yes, if disclosed in the pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for what to
include — acceptance is still up to the maintainer.

**Where do I report a bug or get in touch?**
See "Links" above.
