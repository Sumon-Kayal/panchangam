# Changelog

## [1.5] — Unreleased

- Rename the application to Panchangam (formerly Mint Calendar CE); preserve the Debian package name, executable, application ID and settings schema.

- Import GNOME Calendar 51.0's GListModel core, timeline/subscriber rewrite, event widget pool, search, agenda/month/week views and event editor changes.
- Include upstream 51.0 event-list tests and updated translations, including Lao, Māori and Norwegian Nynorsk.
- Adapt newer UI widgets/properties and modern GTK CSS syntax for the Noble baseline; preserve the writable-calendar watch backport and independent CE identities.
- Include upstream map location actions, Teams link extraction, event-duration fixes and rendering optimizations. Fresh CI and real Mint validation remain required.
- Backport LF/CRLF iCalendar discovery and expanded test-server fixtures.
- Correct Ctrl+scroll week-view zoom direction.
- Preserve user-configured EDS refresh interval and enablement rather than forcing a 30-minute refresh at startup.
- Add the CE support URL to About; synchronize package, Meson and AppStream version metadata.
- Keep the Mint 22.x / Noble dependency floor, identifiers, packaging and CI checks.
- Add explicit Blueprint closure return-type casts for the pinned compiler.
- Correct the tagged-release artifact download name to match the upload.
- Preserve the saved Week/Month view through narrow-window Agenda fallback; restore the desktop view when widening.
- Synchronize documentation and Panchangam-specific gettext catalogue entries; preserve upstream translations and credits.

- Rename the GitHub repository to `panchangam` and synchronize project URLs, AppStream links and weather-service contact metadata without changing installed identities.
- Reorganize the README and detailed documentation under `docs/`.
- Add AI-assisted branding labels for the remaining six locales and restore read-only translation extraction and validation on the active repository.

See [UPSTREAM_PORT.md](docs/UPSTREAM_PORT.md) for provenance, adaptations and outstanding validation.

## [1.0] — Earlier development (not published)

### Maintenance scope

- Position CE as a community-maintained calendar for the older Mint 22 LTS family while newer Mint versions move toward the official calendar.
- Define the best-effort maintenance policy and April 2029 upstream lifecycle in [SUPPORT.md](SUPPORT.md); no automatic GNOME rebases or support for LMDE/newer Mint bases.

### Release hardening

- Target Linux Mint 22.x exclusively; pin every CI and publishing job to Ubuntu 24.04 Noble and enforce the runner OS/version.

- Set the main window icon explicitly, normalize embedded UI resource paths, and identify HTTP requests as Mint Calendar CE.
- Retain GTK expression watches and the backing model safely; add a regression test.
- Correct the test schema directory and run CodeQL with manual compilation tracing.
- Consolidate release publishing, validate tag/package versions, and publish SHA-256 checksums.
- Normalize package conflict paths and test installation, startup and removal alongside GNOME Calendar.
- Pin the Blueprint compiler commit; add memory sanitizer and manual reproducibility checks.


First independent release. Built on GNOME Calendar 50.0, with Linux Mint's own compatibility
patch carried forward, ported to run on Linux Mint 22 / Ubuntu 24.04's own GTK4/libadwaita
stack, and packaged to install alongside Mint's original `gnome-calendar`.

### New, compared with Linux Mint's `gnome-calendar` 48.1+mint1

- **Meeting attendees & organizer support** — attendee list, RSVP-style rows, and
  attendee/organizer details in the event editor
- **Refreshed interface** — newer calendar sidebar, toolbar, and shared date/calendar-picker
  widgets
- **Targets Mint 22.x on Ubuntu 24.04 Noble** — no PPA, container, or newer Ubuntu base needed; the
  newer feature set was ported down to Mint 22 / Ubuntu 24.04's own GTK4/libadwaita versions
  (earlier builds validated on Noble CI; fresh checks and real Mint desktop validation remain required)
- **Installs alongside the original package** — separate binary, application ID, D-Bus
  service, GSettings schema, search provider, and data directory (see table below)
- **Mint Calendar CE branding** — new name, new Mint-Y-Dark-inspired icon
- **Automated builds** — GitHub Actions CI with CodeQL security scanning on pushes/PRs to main,
  weekly schedule, and manual dispatch

### Kept

- Linux Mint's desktop-environment-aware Settings launcher patch, carried forward unchanged
- All 77 existing translation languages

### Identity

| Component | Linux Mint's `gnome-calendar` | Mint Calendar CE |
|---|---|---|
| Binary | `gnome-calendar` | `mint-calendar-ce` |
| Application ID | `org.gnome.Calendar` | `org.mint.calendar.ce` |
| D-Bus service | `org.gnome.Calendar.service` | `org.mint.calendar.ce.service` |
| GSettings schema | `org.gnome.Calendar` | `org.mint.calendar.ce` |
| Search provider | `org.gnome.Calendar.search-provider.ini` | `org.mint.calendar.ce.search-provider.ini` |
| Data directory | `gnome-calendar` | `mint-calendar-ce` |
| Versioning | Tracks upstream/Mint (`48.1+mint1`-style) | Independent, starting at `1.0` |

---

For the full technical story — why GNOME Calendar 50, the compatibility porting work, build/CI
decisions, and outstanding cleanup — see [DEVELOPMENT_HISTORY.md](docs/DEVELOPMENT_HISTORY.md).
