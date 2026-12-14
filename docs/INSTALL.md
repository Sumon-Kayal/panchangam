# Installation and removal

[Documentation index](README.md) · [Project home](../README.md)

## Supported systems

Panchangam targets Linux Mint 22.x on the Ubuntu 24.04 Noble base, primarily Cinnamon. It uses GTK4 and libadwaita and can coexist with a GTK3 desktop. No native GTK3 UI is provided. Other distributions and Mint major releases are outside the [support scope](../SUPPORT.md).

## Obtain the package

Version 1.5 is unreleased. Once published, download the main Debian package for your architecture and `SHA256SUMS` from [Releases](https://github.com/Sumon-Kayal/panchangam/releases). For development testing, use an artifact from a successful [build workflow](https://github.com/Sumon-Kayal/panchangam/actions/workflows/build-debug-release.yml) or follow the [build guide](BUILD.md). Extract the downloaded artifact archive before installing.

Verify release assets using the checksum file from that release, in the download directory:

```sh
sha256sum -c SHA256SUMS
```

Install the main application package (example for an amd64 build; substitute your actual filename, not the optional debug-symbol package):

```sh
sudo apt install ./mint-calendar-ce_1.5_amd64.deb
```

Launch Panchangam from the applications menu or run:

```sh
mint-calendar-ce
```

## Coexistence with GNOME Calendar

The package is designed to install alongside the original `gnome-calendar` without replacing its files. Installing GNOME Calendar is not a requirement for Panchangam. The separate identifiers are retained from Mint Calendar CE for upgrade compatibility.

| Component | Identity |
| --- | --- |
| Package and binary | `mint-calendar-ce` |
| Application ID and GSettings schema | `org.mint.calendar.ce` |
| Desktop entry | `org.mint.calendar.ce.desktop` |
| D-Bus service | `org.mint.calendar.ce.service` |
| AppStream ID | `org.mint.calendar.ce` |
| Gettext domain and private data directory | `mint-calendar-ce` |
| Search provider (release) | `/org/mint/calendar/ce/SearchProvider` |
| Search provider (development) | `/org/mint/calendar/ce/Devel/SearchProvider` |

Noble CI checks package ownership and co-installation, startup and removal. This does not certify real Mint desktop integration. The release candidate still needs testing on a real Mint 22.x system, including themes and calendar synchronization. The applications use Evolution Data Server, so separate application identities do not imply separate calendar accounts or event data.

## Uninstall

```sh
sudo apt remove mint-calendar-ce
```

This removes the Panchangam package without intentionally removing the original GNOME Calendar. Back up important calendar data before experimenting with development packages.

## Troubleshooting

Report the Mint version, desktop environment, architecture, application version or commit and reproducible steps through the [issue tracker](https://github.com/Sumon-Kayal/panchangam/issues). Do not include personal event data or credentials.
