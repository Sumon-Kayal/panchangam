# Development History

[Documentation index](README.md) · [Project home](../README.md)

This is the story of how Panchangam (formerly Mint Calendar CE) got built — decisions made, dead ends hit, and
what's still open. For "what's different from Linux Mint's own Calendar," see
[CHANGELOG.md](../CHANGELOG.md). For build instructions and the technical reference for every
compatibility fix, see [BUILD.md](BUILD.md).

## Long-term scope

The project now deliberately serves Linux Mint 22.x on Noble as an older-LTS maintenance edition, rather than pursuing newer Mint releases or LMDE. The official calendar's development motivates this narrower scope; see [SUPPORT.md](../SUPPORT.md). Maintenance is best-effort through the upstream April 2029 lifecycle, with no guaranteed schedule.

## Rebasing onto GNOME Calendar 50

Linux Mint's own `gnome-calendar` package (`48.1+mint1`) is GNOME Calendar 48 plus one Mint
patch. CE rebases that onto upstream GNOME Calendar's tagged **v50.0** — two feature releases
newer — to bring in meeting attendee/organizer support, the refreshed sidebar and event-editor
UI, and GNOME's move to Blueprint (`.blp`) for UI definitions instead of hand-written `.ui`
XML. An earlier iteration tracked upstream `main` mid-development (`51.beta`); that was
replaced with the stable v50.0 tag before v1.0.

None of the v50.0 feature work itself is CE's doing — it's upstream GNOME development. What CE
added is getting that feature set to actually run on Mint 22.

## Porting v50.0 down to Mint 22 / Ubuntu 24.04

v50.0 expects GTK4 `>= 4.21.2` and libadwaita `>= 1.8~alpha` — newer than Mint 22 / Ubuntu
24.04 ship. Two alternatives were tried and ruled out before porting the code itself:

- `ppa:savoury1/gtk4` doesn't provide a newer GTK4 for Noble — confirmed via a real CI run, it
  404s for the Noble suite. That PPA's actual purpose is backporting an *old* GTK4 to ancient
  LTS releases, not providing a current one here.
- Building directly on **Ubuntu 26.04** worked — it proved the v50.0 code could build — but the
  resulting `.deb` couldn't install on an actual Mint 22 system, because it linked against
  newer libraries Mint 22 doesn't have. That stage is retained as development history, not the
  supported build target.

The approach that stuck: port the v50.0 source to build against Mint 22 / Ubuntu 24.04's actual
GTK4 4.14 / libadwaita 1.5 stack. That meant real per-widget substitutions everywhere v50.0
used a libadwaita widget that doesn't exist at this floor — `Adw.ButtonRow`, `Adw.ToggleGroup`,
`Adw.Spinner`, `Adw.InlineViewSwitcher`, the whole `Adw.ShortcutsDialog` shortcuts window, plus
a couple of removed GTK properties and one manually-backported API
(`gtk_filter_list_model_set_watch_items()`). The full list, file by file, is in BUILD.md's
[Compatibility fixes](BUILD.md#compatibility-fixes-from-the-v500-base) section — it was checked
against a clean upstream v50.0 checkout to confirm every file that differs maps to one of those
fixes, so nothing else was silently dropped porting it down. An earlier CI build completed 350/350 targets with all 10 tests passing; the current candidate needs fresh validation.

## The blueprint-compiler gap

A separate, build-tool-only issue: Ubuntu 24.04 ships `blueprint-compiler` 0.12.0, and v50.0's
`.blp` files use the `not-swapped` signal flag across 30 files — that version's parser doesn't
recognize it. This isn't fork-specific; it's genuine upstream v50.0 usage. Since
blueprint-compiler only runs at build time (it compiles `.blp` → `.ui`, and nothing about which
version did that is retained in the installed app), the fix was a meson wrap pinning
blueprint-compiler 0.16.0, with every `find_program('blueprint-compiler', ...)` call requiring
`>= 0.14.0` so meson falls back to building the pinned version automatically when needed.

That surfaced two more packaging-only issues once CI actually reached the packaging step:
`dpkg-buildpackage` runs meson with `--wrap-mode=nodownload`, which blocks the wrap from being
fetched *mid-build* (fixed with an explicit `meson subprojects download` step in
the former `release-deb.yml` (now consolidated into `build-debug-release.yml`), run earlier while the job still has network access); and `debhelper`'s meson
support installs via plain `ninja install` rather than `meson install` (a still-open debhelper
limitation, Debian bug #1006805), which doesn't understand the `--skip-subprojects` flag needed
to keep the wrap's own files out of the package — fixed by having `debian/rules`'
`override_dh_auto_install` call `meson install --skip-subprojects blueprint-compiler` directly.

## Linux Mint's compatibility patch

Mint's one patch on top of stock GNOME Calendar — a desktop-environment-aware Settings
launcher, `gcal_utils_launch_gnome_settings()` in `src/utils/gcal-utils.c` — was carried
forward into the v50.0 base. It was checked directly against Mint's `48.1+mint1` source: the
function body is byte-for-byte identical.

## Package isolation & coexistence

CE is meant to install next to Mint's original `gnome-calendar`, not replace it, so every
system-visible identity was made independent rather than shared: binary name, application ID,
desktop entry, D-Bus service, GSettings schema and path, search-provider identity, AppStream
ID, gettext domain, and private data directory. The full before/after table is in
[BUILD.md](BUILD.md#independent-package-identity-and-coexistence). Internal `gcal_*` C symbols
and embedded `/org/gnome/calendar/...` resource-path strings were deliberately *not* mechanically
renamed — they're internal implementation detail, not installed filesystem paths, so they don't
create package-ownership conflicts either way.

One specific bug this surfaced: the release/development search-provider paths generated by the
`.ini` template and the ones registered/unregistered by the runtime D-Bus code had drifted out
of sync (a `DevelDevel`/`ceDevel` mismatch). Both now consistently use
`/org/mint/calendar/ce/SearchProvider` (release) and `/org/mint/calendar/ce/Devel/SearchProvider`
(development).

CI includes a normalized non-directory file-list comparison against an installed
`gnome-calendar` package, intended to detect overlapping paths (see BUILD.md's
[coexistence test](BUILD.md#coexistence-test)). However, this CI validation runs on Ubuntu 24.04
runners — runtime validation on a real Linux Mint 22 system is still planned for release
validation.

## Known issues / outstanding cleanup

- ~~**In-app icons broken**~~ — **fixed.** `src/gui/icons/icons.gresource.xml` declared the old
  `/org/gnome/calendar/icons/scalable/emblems/` prefix while `gcal_application_new()` sets
  `resource-base-path` to `/org/mint/calendar/ce`; GTK derives its icon search path from that
  base, so the ~15 in-app emblem icons (view switcher, reminders, share, etc.) couldn't
  resolve. Prefix corrected to match.
- ~~**Taskbar/window-manager icon mismatch**~~ — **fixed.** The desktop file's
  `StartupWMClass` was hardcoded to `mint-calendar-ce` rather than tracking the actual
  profile-aware application ID, and `g_set_prgname()` was never called at all. Both matter most
  for `-Dprofile=development` builds, where the real app ID carries a `.Devel` suffix the
  hardcoded value never accounted for. `StartupWMClass` is now generated from the same
  `application_id` meson variable used everywhere else, and `main.c` calls
  `g_set_prgname(APPLICATION_ID)` on startup.
- **Historical partial namespace isolation** — six `.gresource.xml` files (`event-editor`, `views`,
  `common`, `calendar-management`, `importer`, `theme`) plus their matching `.c`
  template-loader strings previously referenced `/org/gnome/calendar/...` internally. These are
  self-consistent — each file's declared prefix matches exactly what the corresponding C code
  requests — so those paths did not themselves cause package conflicts. PR #13 migrated matching private UI prefixes and lookups; see the follow-up below.
- **`debian/rules` execute bit** — has shown up as `0664` rather than `0755` in at least one
  source snapshot reviewed. `dpkg-buildpackage` needs it executable; likely just that snapshot
  losing the bit in transit, but worth confirming directly in the repository before a release
  build.
- **`debian/watch`** — intentionally not carried over from upstream, since CE isn't a straight
  repackaging of a watchable upstream release feed and the old file pointed at
  `gitlab.gnome.org`. Worth a deliberate decision either way rather than leaving it silently
  absent.
- **`gtk_filter_list_model_set_watch_items()` backport** — new code written for this port
  (`gcal_create_writable_calendars_model()` in `gcal-utils.c`), not carried over from anywhere.
  PR #13 added retained ownership and regression coverage; fresh sanitizer and desktop results are still required.

## Translations

The upstream GNOME Calendar community catalogues and translator credits are retained. v1.5 registers 76 locales in `po/LINGUAS`. Panchangam is a fixed product name; its About and Quit labels have AI-assisted drafts for all 76 locales. Other untranslated text falls back to English until reviewed by translators. PR #13 merged the refreshed gettext catalogues; subsequent maintenance restores read-only CI extraction and preserves accepted translator edits.

## Release hardening (PR #13)

The release pipeline was consolidated, package ownership checks normalized, and a co-installation/startup/removal smoke test added. The GTK writable-calendar backport retains its watches and source model, with regression coverage. CodeQL now uses manual build tracing; dedicated memory-sanitizer and manual reproducibility workflows were added. These changes require fresh CI validation and real Mint desktop testing.

The follow-up namespace cleanup migrated the remaining private UI resource prefixes and their C template lookups together. Earlier references above describe the historical layout, not the current tree.

## GNOME Calendar 51.0 and CE v1.5

The maintainer supplied a GNOME Calendar 51.0 source archive. Initial integration selectively backported iCalendar discovery, its tests, refresh-setting preservation, week zoom and the About support link. At that initial stage the upstream 51.0 core rewrite had not yet been integrated; the 50.0-derived runtime remained in place. CE version 1.5 is an unreleased development version. See [UPSTREAM_PORT.md](UPSTREAM_PORT.md).

### 51.0 source migration

The upstream 51.0 source delta was integrated as one coordinated change, including the GListModel engine, timeline, dependent views, event editor, tests and translations. The existing CE settings launcher, writable-calendar compatibility helper, resource namespace, packaging, version and Noble build floor were retained. Newer UI and stylesheet constructs were adapted. Commit `c0b2eba` passed the Noble package and sanitizer workflows; real Mint desktop validation remains outstanding. The earlier 50.0-derived partial-port paragraph above records the previous stage.

## Panchangam branding (v1.5)

The user-facing application name changes from Mint Calendar CE to Panchangam. Existing package, executable, application ID, GSettings, D-Bus, icon and repository identities remain unchanged for upgrade compatibility.

### Review follow-up

CodeRabbit identified a release artifact mismatch and CodeAnt identified a desktop view preference bug. Commit `91d25aa` corrects the artifact download name and preserves Week/Month preferences through temporary Agenda fallback. Fresh CI, tagged release publishing and interactive resize tests remain required.
