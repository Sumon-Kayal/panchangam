#!/usr/bin/env python3
"""Refresh gettext source references and catalogues on the Noble build base."""
import argparse
import json
import pathlib
import re
import subprocess
import sys

import polib

ROOT = pathlib.Path(__file__).resolve().parents[1]
PO = ROOT / "po"
DOMAIN = "mint-calendar-ce"
BRAND = "Panchangam"
ABOUT = "_About Panchangam"
QUIT = "Quit Panchangam"
KEYWORDS = "Calendar;Event;Reminder;Mint;"

def run(*args):
    return subprocess.run(args, cwd=ROOT, check=True, text=True)

def list_locales():
    return [line.strip() for line in (PO / "LINGUAS").read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]

def refresh_potfiles():
    path = PO / "POTFILES.in"
    old = path.read_text(encoding="utf-8").splitlines()
    paths = {line.strip() for line in old if line.strip() and not line.startswith("#")}
    tracked = subprocess.check_output(["git", "ls-files", "-z", "src"], cwd=ROOT).decode().split("\0")
    marker = re.compile(r"\b(?:_|N_|C_|NC_|gettext|ngettext|g_dpgettext2|g_dngettext)\s*\(")
    for name in tracked:
        if name.endswith((".c", ".h", ".blp")):
            source = ROOT / name
            if marker.search(source.read_text(encoding="utf-8")):
                paths.add(name)
    for name in paths:
        if not (ROOT / name).is_file():
            raise RuntimeError(f"Missing gettext source: {name}")
    path.write_text("# List of source files containing translatable strings.\n"
                    "# Please keep this file sorted alphabetically.\n" +
                    "\n".join(sorted(paths)) + "\n", encoding="utf-8")

def entry(po, msgid):
    result = po.find(msgid, include_obsolete_entries=False, msgctxt=None)
    if result is None or result.msgctxt is not None:
        raise RuntimeError(f"Missing required catalogue entry: {msgid}")
    return result

def complete(item, value):
    item.msgstr = value
    item.flags = [flag for flag in item.flags if flag != "fuzzy"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-dir", required=True,
                        help="Configured Meson build directory")
    parser.add_argument("--report", type=pathlib.Path, help="Optional JSON coverage report")
    args = parser.parse_args()
    locales = list_locales()
    if len(locales) != len(set(locales)):
        raise RuntimeError("Duplicate locale in LINGUAS")
    actual = {p.stem for p in PO.glob("*.po")}
    if set(locales) != actual:
        raise RuntimeError(f"LINGUAS mismatch: {set(locales) ^ actual}")
    drafts = json.loads((PO / "branding-translations.json").read_text(encoding="utf-8"))
    if set(drafts) != set(locales):
        raise RuntimeError(f"Branding locale mismatch: {set(drafts) ^ set(locales)}")
    refresh_potfiles()
    run("meson", "compile", "-C", args.build_dir, DOMAIN + "-pot")
    pot = PO / (DOMAIN + ".pot")
    template = polib.pofile(str(pot))
    for msgid in (BRAND, ABOUT, QUIT, KEYWORDS, "Organizer"):
        entry(template, msgid)

    report = []
    for locale in locales:
        path = PO / (locale + ".po")
        # Keep historical/obsolete messages and translator metadata.
        run("msgmerge", "--update", "--backup=none", "--previous", str(path), str(pot))
        po = polib.pofile(str(path))
        complete(entry(po, BRAND), BRAND)
        if locale in drafts:
            about, quit_text = drafts[locale]
            if about.count("_") != 1 or BRAND not in about or BRAND not in quit_text:
                raise RuntimeError(f"Invalid branding draft: {locale}")
            # Seed missing or fuzzy labels without overwriting translator edits.
            for msgid, draft in ((ABOUT, about), (QUIT, quit_text)):
                item = entry(po, msgid)
                if not item.msgstr or "fuzzy" in item.flags:
                    complete(item, draft)
        keywords = entry(po, KEYWORDS)
        # Existing translated keywords are preserved. If missing, the English
        # source is the normal fallback; do not fabricate a locale translation.
        if keywords.msgstr and not keywords.msgstr.endswith(";"):
            raise RuntimeError(f"Invalid keyword separator in {locale}")
        po.save(str(path))
        run("msgfmt", "--check", "--statistics", "-o", "/dev/null", str(path))
        report.append({
            "locale": locale,
            "translated": len(po.translated_entries()),
            "fuzzy": len(po.fuzzy_entries()),
            "untranslated": len(po.untranslated_entries()),
            "branding_draft": locale in drafts,
        })

    result = json.dumps({"locales": report, "template_messages": len(template)}, ensure_ascii=False, indent=2)
    if args.report:
        args.report.write_text(result + "\n", encoding="utf-8")
    print(result)
    print(f"Validated {len(locales)} catalogues; AI-drafted labels for {len(drafts)} locales.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
