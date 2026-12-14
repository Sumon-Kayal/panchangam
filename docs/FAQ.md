# Frequently asked questions

[Documentation index](README.md) · [Project home](../README.md)

## What is Panchangam?

An independent community fork of GNOME Calendar 51.0 for Linux Mint 22.x, formerly named Mint Calendar CE. It carries forward the Mint settings integration and adapts the newer GTK/libadwaita code to Noble.

## How does it compare with other calendars?

| | Mint's GNOME Calendar (48.1+mint1 reference) | Upstream GNOME Calendar 51.0 | Panchangam 1.5 |
| --- | --- | --- | --- |
| Feature base | GNOME Calendar 48.1 | GNOME Calendar 51.0 | GNOME Calendar 51.0 |
| Mint compatibility patch | Yes | No | Carried forward |
| Packaging | Mint distro package | Upstream project | Independent native Debian package |
| Official Mint project | Yes | No | No |

The reference versions describe the project's historical porting baseline, not a claim about the newest upstream release or current Mint repositories.

## Is it an official Linux Mint project?

No. It is community-maintained, not endorsed by Linux Mint or GNOME, and not a competing upstream project to Clockenstein.

## Can I install it alongside GNOME Calendar?

That is the packaging design. See [installation and package coexistence](INSTALL.md) for identifiers, commands and validation caveats.

## Does it support GTK3?

It can coexist with GTK3 Cinnamon and other GTK3 applications. Panchangam itself uses GTK4 and libadwaita; there is no GTK3-only runtime or guaranteed theme parity.

## Which operating systems are supported?

Linux Mint 22.x on Noble. Older or newer Mint major releases, LMDE, standalone Ubuntu and other distributions are outside the [support policy](../SUPPORT.md).

## Is there a Flatpak, Snap or AppImage?

No. The project targets native Debian packages only.

## Why version 1.5 instead of 51.0?

The fork has an independent version scheme. GNOME Calendar 51.0 is its upstream source base.

## Will every new GNOME Calendar release be ported?

No. Selective compatible backports, security and stability take priority over updating the upstream version.

## Has it been tested?

The merged v1.5 baseline (`c5eccbf`) passed the [Noble package build](https://github.com/Sumon-Kayal/panchangam/actions/runs/49224629698) and [memory sanitizers](https://github.com/Sumon-Kayal/panchangam/actions/runs/49224629692). The package build includes ownership and smoke checks. Real Mint desktop testing, current release-candidate validation, tagged publishing and human translation proofreading remain outstanding. See [upstream port](UPSTREAM_PORT.md) for the release gates.

## Can I contribute with AI tools?

Yes, provided their use is disclosed and the contribution satisfies the [contribution guidelines](../CONTRIBUTING.md).
