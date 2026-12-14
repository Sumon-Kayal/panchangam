<div align="center">
  <img src="data/icons/hicolor/scalable/apps/org.mint.calendar.ce.svg" width="128" height="128" alt="Panchangam icon">

  <h1>Panchangam</h1>

  <p>A community-maintained desktop calendar for Linux Mint 22 LTS.</p>

  [![Build](https://github.com/Sumon-Kayal/panchangam/actions/workflows/build-debug-release.yml/badge.svg?branch=main)](https://github.com/Sumon-Kayal/panchangam/actions/workflows/build-debug-release.yml)
  [![Memory sanitizers](https://github.com/Sumon-Kayal/panchangam/actions/workflows/memory-sanitizers.yml/badge.svg?branch=main)](https://github.com/Sumon-Kayal/panchangam/actions/workflows/memory-sanitizers.yml)
  [![CodeQL](https://github.com/Sumon-Kayal/panchangam/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Sumon-Kayal/panchangam/actions/workflows/codeql.yml)
  [![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](COPYING)

  [Documentation](docs/README.md) · [Releases](https://github.com/Sumon-Kayal/panchangam/releases) · [Report an issue](https://github.com/Sumon-Kayal/panchangam/issues)
</div>

## About

Panchangam (formerly Mint Calendar CE) brings GNOME Calendar 51.0 to the Linux Mint 22 LTS family, carrying forward Linux Mint's compatibility work and adapting the newer calendar to the libraries already provided by Noble. It is independent of the Linux Mint and GNOME projects.

The project prioritizes stability, security and compatible backports rather than automatically following every new GNOME release. See the [support policy](SUPPORT.md) for the maintenance scope.

> [!NOTE]
> Version 1.5 is in development. There is currently no published GitHub release. The merged v1.5 baseline passed Noble package and memory-sanitizer CI; real Linux Mint desktop testing is still required.

## Features

- Month, week and adaptive agenda views.
- Event creation and editing, reminders, recurrence and attendee management.
- Local and supported online calendars through Evolution Data Server.
- Calendar search, iCalendar import, meeting links and map actions.
- GTK4/libadwaita interface with compatibility adaptations for Linux Mint 22.
- 76 registered translation locales, with coverage varying by language.
- Independent native Debian packaging designed to coexist with GNOME Calendar.

## Screenshot

![Historical month-view screenshot](Screenshots/month-view.png)

*Screenshot from earlier Mint Calendar CE development; the v1.5 interface may differ.*

## Requirements

| Component | Supported baseline |
| --- | --- |
| Distribution | Linux Mint 22.x (Ubuntu 24.04 Noble base) |
| Desktop | Cinnamon (primary target) |
| GTK | GTK4 >= 4.14.2 |
| libadwaita | >= 1.5.0 |
| GLib | >= 2.80.0 |
| Package format | Native `.deb` |

Panchangam can coexist with Cinnamon's GTK3 desktop and applications, but is not a GTK3-native application. No third-party PPA or GNOME Shell is required. Standalone Ubuntu, LMDE and other Mint major releases are outside the supported release scope.

## Getting started

When a release is published, download the appropriate `.deb` from [Releases](https://github.com/Sumon-Kayal/panchangam/releases). For development testing, use an artifact from a successful [package build](https://github.com/Sumon-Kayal/panchangam/actions/workflows/build-debug-release.yml) or build from source.

Install the main package (replace the example filename with the downloaded file):

```sh
sudo apt install ./mint-calendar-ce_1.5_amd64.deb
```

The package name and executable remain `mint-calendar-ce`, and the application ID remains `org.mint.calendar.ce`.

See the [installation guide](docs/INSTALL.md) for verification, launching, coexistence and removal.

## Building from source

```sh
git clone https://github.com/Sumon-Kayal/panchangam.git
cd panchangam
```

Follow the [build guide](docs/BUILD.md) for dependencies, Meson builds, Debian packaging, testing and translation maintenance.

## Documentation

| Document | Description |
| --- | --- |
| [Documentation index](docs/README.md) | All project guides |
| [Installation](docs/INSTALL.md) | Install, verify, launch and remove |
| [Build guide](docs/BUILD.md) | Build, test, package and maintain translations |
| [Upstream port](docs/UPSTREAM_PORT.md) | GNOME Calendar 51.0 provenance and compatibility |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Earlier development and design decisions |
| [Developer guide](docs/HACKING.md) | Coding conventions |
| [FAQ](docs/FAQ.md) | Project comparison and common questions |
| [Changelog](CHANGELOG.md) | Version history |
| [Support policy](SUPPORT.md) | Supported releases and maintenance |

## Contributing

Bug reports, compatible fixes and translation contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), including the AI-assisted contribution policy, before submitting changes.

## License and credits

Panchangam is licensed under the [GNU General Public License v3.0 or later](COPYING). It is based on [GNOME Calendar](https://gitlab.gnome.org/GNOME/gnome-calendar) and carries forward [Linux Mint's calendar compatibility work](https://gitlab.com/linuxmint/pins/mint/gnome-calendar). See [THANKS.md](THANKS.md) for acknowledgments.
