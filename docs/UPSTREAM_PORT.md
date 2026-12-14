# GNOME Calendar 51.0 port

[Documentation index](README.md) · [Project home](../README.md)

Panchangam v1.5 is an unreleased source-migration candidate. The merged v1.5 baseline `c5eccbf` passed Noble package and sanitizer CI; later changes require fresh validation and real Mint desktop behavior is not yet established.

## Source provenance

- Supplied archive: `gnome-calendar-51.0.tar.gz`
- Archive SHA-256: `a55b234cf83a898368d1b98d2bcf0219b15c366ec1abd981dc985a9d1deafdee`
- Upstream 51.0 commit: `e7f284ae2770b1e546727b0526f7420a242c9b28`
- Upstream 50.0 commit: `ff4d7f7d59ef2413a10c6f4304cb069a5a3e81d2`
- Source: https://gitlab.gnome.org/GNOME/gnome-calendar
- Git mirror: https://github.com/GNOME/gnome-calendar

The archive was inspected and the Git blob hashes of its Meson file and source-discoverer file matched the 51.0 mirror tag. The source migration uses the matching upstream Git mirror delta. The compressed archive itself is not vendored.

## Integrated source changes

- Upstream 51.0 core: GListModel event list, timeline and subscribers, search and calendar monitor changes.
- Month, week and agenda views, event widget pooling, keyboard navigation, map location actions and event-editor changes.
- Updated translations, new Lao, Māori and Norwegian Nynorsk catalogs, and upstream event-list and utility tests.
- Preserve CE settings launcher, window icon, package and resource identity, GSettings schema, D-Bus path, Blueprint pin, watch-lifetime helper and regression test.
- Replace unsupported widgets and properties with ActionRow, GtkToggleButton, GtkSpinner and ViewSwitcher; retain the GtkShortcutsWindow.
- Convert stylesheet custom properties, media rules and modern color functions to GTK 4.14-compatible forms, with separate dark and high-contrast variants.
- Keep GTK >= 4.14.2, libadwaita >= 1.5.0 and GLib >= 2.80.0 as the declared floor, native Debian packaging and Noble-only CI.

## Release gates

- [x] Noble compilation and Blueprint validation at `c5eccbf` ([package build](https://github.com/Sumon-Kayal/panchangam/actions/runs/49224629698)).
- [x] ASan/UBSan build and tests at `c5eccbf` ([sanitizers](https://github.com/Sumon-Kayal/panchangam/actions/runs/49224629692)), including package ownership, installation/startup/coexistence/removal and Lintian in the package job.
- [ ] Fresh CI on the release candidate, current CodeQL and manual reproducibility checks.
- [ ] Tagged publishing and artifact download validation.
- [ ] Real Mint 22.x Cinnamon testing, including calendar sync, recurrence, event duration, meeting links, maps, keyboard navigation, themes and coexistence.

The migration imports the upstream source delta instead of vendoring an archive or replacing the independent fork's packaging. Compatibility adaptations may need further fixes after CI.

## Noble compatibility follow-up

The first full-port CI run failed during Blueprint compilation: the notes closure needed an explicit boolean cast, and agenda filtering used the newer `watch-items` property. The follow-up replaces that property with a custom filter and day notifications, uses GTK list boxes for attendee groups, and corrects attendee model reference ownership. Writable-calendar notifications now have a regression test for item removal and subsequent changes. Explicit closure casts subsequently fixed the remaining compiler errors; `c0b2eba` passed both CI workflows. CodeRabbit and CodeAnt findings were addressed in `91d25aa`: matching release artifact names and preserving desktop view preferences across Agenda fallback. Fresh CI, interactive resize checks and tagged publishing remain required.
