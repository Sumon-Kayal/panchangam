# GNOME Calendar 51.0 port

CE v1.5 is an unreleased development candidate. Its current runtime is GNOME Calendar 50.0-derived with selected 51.0 fixes, not a completed 51.0 rebase.

## Source provenance

- Supplied archive: `gnome-calendar-51.0.tar.gz`
- Archive SHA-256: `a55b234cf83a898368d1b98d2bcf0219b15c366ec1abd981dc985a9d1deafdee`
- Upstream 51.0 commit: `e7f284ae2770b1e546727b0526f7420a242c9b28`
- Upstream 50.0 commit: `ff4d7f7d59ef2413a10c6f4304cb069a5a3e81d2`
- Source: https://gitlab.gnome.org/GNOME/gnome-calendar
- Git mirror: https://github.com/GNOME/gnome-calendar

The archive was inspected and the Git blob hashes of its Meson file and source-discoverer file matched the 51.0 mirror tag. The initial backports use the corresponding upstream source. The compressed archive itself is not vendored.

## Compatibility requirements

Upstream 51.0 requires GTK 4.21.2 and libadwaita 1.8.alpha. Keep CE's GTK 4.14.2 and libadwaita 1.5.0 floors; do not lower declarations without porting APIs and templates. Keep package identity, Mint desktop settings patch, existing GTK compatibility fixes, resource prefixes, native Debian packaging, tests and Noble-only workflows.

## Integrated initially

- Remote iCalendar LF/CRLF detection and upstream regression fixtures.
- Existing EDS refresh settings preservation.
- Week-view Ctrl+scroll zoom direction.
- About support URL, adapted to CE's tracker.

## Remaining review and port work

- GListModel event-list, timeline and subscriber rewrite, and all dependent views.
- Month/agenda/week rendering changes and widget pooling.
- Event-editor changes, including event duration handling and meeting-link extraction.
- New map location action, GTK/libadwaita APIs, Blueprint templates and CSS changes.
- New and revised upstream tests and translations.
- Fresh Noble builds, sanitizer and package tests, and real Mint desktop validation.

The supplied archive's NEWS records these upstream changes; listing them here does not imply they have been integrated. Do not publish v1.5 as a full GNOME Calendar 51.0 port until this work is complete.
