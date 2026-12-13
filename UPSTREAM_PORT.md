# GNOME Calendar 51.0 port

CE v1.5 is an unreleased source-migration candidate, with the upstream 51.0 core, UI, tests and translations integrated. Successful Noble compilation and real Mint desktop behavior have not yet been established.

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

- [ ] Clean Noble compilation and Blueprint template validation.
- [ ] Upstream and CE regression tests, CodeQL, ASan/UBSan.
- [ ] Package ownership, installed startup, removal and reproducibility checks.
- [ ] Real Mint 22.x Cinnamon testing, including calendar sync, recurrence, event duration, meeting links, maps, keyboard navigation, themes and coexistence.

The migration imports the upstream source delta instead of vendoring an archive or replacing the independent fork's packaging. Compatibility adaptations may need further fixes after CI.

## Noble compatibility follow-up

The first full-port CI run failed during Blueprint compilation: the notes closure needed an explicit boolean cast, and agenda filtering used the newer `watch-items` property. The follow-up replaces that property with a custom filter and day notifications, uses GTK list boxes for attendee groups, and corrects attendee model reference ownership. Writable-calendar notifications now have a regression test for item removal and subsequent changes. Fresh CI and Mint runtime validation remain required.
