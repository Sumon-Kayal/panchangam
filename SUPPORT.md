# Support and maintenance policy

Panchangam is an independent, community-maintained calendar for the older Linux Mint 22 LTS family. It preserves the GNOME Calendar experience for users remaining on that base while the Linux Mint team develops its own newer calendar, Clockenstein. It is not a replacement for, or a competing upstream project to, Clockenstein.

## Supported releases

| Release | Base | Project scope |
|---|---|---|
| Linux Mint 22 Wilma | Ubuntu 24.04 Noble | Targeted |
| Linux Mint 22.1 Xia | Ubuntu 24.04 Noble | Targeted |
| Linux Mint 22.2 Zara | Ubuntu 24.04 Noble | Targeted |
| Linux Mint 22.3 Zena | Ubuntu 24.04 Noble | Targeted |
| Any further Mint 22.x point release on Noble | Ubuntu 24.04 Noble | Targeted |
| Mint 21.x and older, newer major Mint releases, LMDE, standalone Ubuntu and other distributions | Other or non-Mint target | Not supported |

Cinnamon is the primary desktop integration target. The inherited Mint settings-launcher compatibility is retained; other Mint 22.x desktops are not independently certified. CI runs on Ubuntu 24.04, not a real Mint desktop. Targeted does not mean every point release or architecture has been tested.

## Maintenance approach

- Keep the Ubuntu 24.04 runtime dependency floor and native Debian package format.
- Prioritize security fixes, data integrity, stability, regression fixes and compatible improvements.
- Panchangam v1.5 migrates the source base to GNOME Calendar 51.0 with Noble compatibility adaptations. The merged baseline `c5eccbf` passed Noble package and sanitizer CI; fresh candidate checks and real Mint desktop validation are required. Newer upstream releases do not automatically trigger a rebase.
- Do not require a newer Ubuntu base, third-party PPA, newer system libraries or a distribution migration.
- Keep package identity independent so the original calendar can remain installed.

The upstream Linux Mint 22.x support period ends in April 2029 ([official release list](https://www.linuxmint.com/download_all.php)). CE aims to remain useful during that lifecycle, subject to community and maintainer capacity; there is no guaranteed release schedule, security SLA or commitment beyond Mint 22's end of life. At that point, reassess maintenance or archive the project. Newer Mint releases and LMDE are outside the project scope regardless of the rollout schedule for the official calendar.

## Release and bug reporting

v1.5 remains unreleased. All jobs use the Noble runner and check its OS version. Release candidates require fresh passing checks and real Mint 22.x desktop validation before a stable release. See [BUILD.md](docs/BUILD.md) for the test and packaging procedure.

Report issues with the Mint version, desktop environment, architecture, CE version or commit, reproduction steps and relevant logs. Remove personal calendar data, credentials and tokens from reports. See [CONTRIBUTING.md](CONTRIBUTING.md).
