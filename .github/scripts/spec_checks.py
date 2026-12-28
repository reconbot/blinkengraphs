"""Checks the spec's data and conventions. Standard library only; no other repo's code.

Usage: spec_checks.py [BASE_REF]. With BASE_REF (a pull request's base), the diff checks run too.
"""

import glob
import json
import os
import re
import subprocess
import sys

errors = []


def fail(msg):
    errors.append(msg)


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def check_json():
    for path in sorted(glob.glob("**/*.json", recursive=True)):
        try:
            with open(path, encoding="utf-8") as f:
                json.load(f)
        except (ValueError, UnicodeDecodeError) as e:
            fail(f"{path}: invalid JSON: {e}")


HEX = re.compile(r"^#[0-9a-f]{6}$")
THEME_META = {"format", "id", "name", "author", "source", "license"}


def color_paths(group, prefix=""):
    """Every color token under a group, as {"section.cpu": "#rrggbb"}."""
    out = {}
    for k, v in group.items():
        if k.startswith("$"):
            continue
        if isinstance(v, dict) and "$value" in v:
            out[prefix + k] = v["$value"]
        elif isinstance(v, dict):
            out.update(color_paths(v, prefix + k + "."))
    return out


def luminance(hex_color):
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


# WCAG 2.2: 4.5:1 for text, 3:1 for weak text and graphics (tokens/README.md, Themes).
THEME_CONTRAST = [
    ("surface.text", "surface.card", 4.5),
    ("surface.text", "surface.background", 4.5),
    ("surface.text-weak", "surface.card", 3.0),
    ("surface.accent-text", "surface.accent", 4.5),
]

# Theme format 2's `style` group: each number's allowed range (tokens/README.md, Style).
STYLE_RANGES = {
    "line-width": (0.5, 4),
    "fill-opacity": (0, 1),
    "glow": (0, 12),
    "text-glow": (0, 12),
    "crt": (0, 1),
    "corner-radius": (0, 16),
    "border-width": (0, 3),
}
FONTS = {"system-ui", "monospace"}
STROKES = {"solid", "dashed", "dotted"}


def check_style(path, style, sections):
    for k, (lo, hi) in STYLE_RANGES.items():
        v = style.get(k, {}).get("$value")
        if not isinstance(v, (int, float)) or not lo <= v <= hi:
            fail(f"{path}: style.{k} is {v!r}, not a number from {lo} to {hi}")
    if style.get("font", {}).get("$value") not in FONTS:
        fail(f"{path}: style.font is not one of {sorted(FONTS)}")
    strokes = style.get("stroke", {})
    if set(k for k in strokes if not k.startswith("$")) != sections:
        fail(f"{path}: style.stroke must name each of {sorted(sections)}")
    for k, v in strokes.items():
        if not k.startswith("$") and v.get("$value") not in STROKES:
            fail(f"{path}: style.stroke.{k} is not one of {sorted(STROKES)}")


def check_themes():
    with open("tokens/blinkengraphs.tokens.json", encoding="utf-8") as f:
        base = json.load(f)
    required = set(color_paths(base["color"]))
    sections = set(k for k in base["color"]["section"] if not k.startswith("$"))
    check_style("tokens/blinkengraphs.tokens.json", base.get("style", {}), sections)
    for path in sorted(glob.glob("tokens/themes/*.tokens.json")):
        with open(path, encoding="utf-8") as f:
            theme = json.load(f)
        meta = theme.get("$extensions", {}).get("app.blinkengraphs.theme", {})
        if missing := THEME_META - set(meta):
            fail(f"{path}: theme metadata lacks {sorted(missing)}")
        if meta.get("id") != os.path.basename(path).removesuffix(".tokens.json"):
            fail(f"{path}: id {meta.get('id')!r} is not the file name")
        if meta.get("format") != 2:
            fail(f"{path}: a shipped Theme is format 2, not {meta.get('format')!r}")
        check_style(path, theme.get("style", {}), sections)
        appearances = [a for a in ("dark", "light") if a in theme]
        if not appearances:
            fail(f"{path}: has neither a dark nor a light appearance")
        for a in appearances:
            colors = color_paths(theme[a].get("color", {}))
            if gap := required - set(colors):
                fail(f"{path}: {a} lacks {sorted(gap)}")
            for k, v in colors.items():
                if not HEX.match(str(v)):
                    fail(f"{path}: {a} color.{k} is {v!r}, not #rrggbb")
            if gap or any(not HEX.match(str(v)) for v in colors.values()):
                continue
            for fg, bg, least in THEME_CONTRAST:
                ratio = contrast(colors[fg], colors[bg])
                if ratio < least:
                    fail(f"{path}: {a} {fg} on {bg} is {ratio:.2f}:1, under {least}:1")


def check_vector_names():
    for path in sorted(glob.glob("vectors/**/*.json", recursive=True)):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except ValueError:
            continue  # reported by check_json
        if not isinstance(data, dict):
            fail(f"{path}: a vector file is a JSON object")
            continue
        if "description" not in data and "name" not in data:
            fail(f"{path}: a vector has a `name` or a `description`")
        stem = os.path.splitext(os.path.basename(path))[0]
        if "name" in data and data["name"] != stem:
            fail(f"{path}: `name` is {data['name']!r}, the filename says {stem!r}")


# Relative Markdown links, and backticked paths under the spec's own directories.
# Bare filenames are skipped: many name a platform repo's file, such as `defaults.override.json`.
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")
EXTERNAL_LINK = re.compile(r"\[[^\]]*\]\([a-z]+:[^)]*\)")
TICKED = re.compile(r"`((?:rules|vectors|docs|fixtures|tokens|brand|lookups)/[^`\s]*)`")


def check_links():
    files = ["README.md", "CLAUDE.md", "CONTEXT.md"] + glob.glob("rules/*.md") + glob.glob("docs/*.md")
    for path in files:
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        here = os.path.dirname(path)
        for target in LINK.findall(text):
            if re.match(r"[a-z]+:", target):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(here, target))):
                fail(f"{path}: link to missing {target}")
        # A path inside an external link's label names a file in that other repo.
        for target in TICKED.findall(EXTERNAL_LINK.sub("", text)):
            if not glob.glob(target.rstrip("/")):
                fail(f"{path}: names missing `{target}`")


def strip_descriptions(o):
    if isinstance(o, dict):
        return {k: strip_descriptions(v) for k, v in o.items() if k != "description"}
    if isinstance(o, list):
        return [strip_descriptions(v) for v in o]
    return o


# release-please reads each commit (the repo rebase-merges), so the marker must be on a commit.
BREAKING = re.compile(r"^\w+(\([^)]*\))?!:|^BREAKING[ -]CHANGE:", re.M)


def check_breaking(base):
    changed = []
    for line in git("diff", "--name-status", f"{base}...HEAD", "--", "vectors").splitlines():
        status, path = line.split("\t")[0], line.split("\t")[-1]
        if status.startswith("A") or not path.endswith(".json"):
            continue
        before = json.loads(git("show", f"{base}:{line.split(chr(9))[1]}"))
        after = None
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                after = json.load(f)
        if after is None or strip_descriptions(before) != strip_descriptions(after):
            changed.append(path)
    if not changed:
        return
    messages = git("log", "--format=%B%x00", f"{base}..HEAD").split("\0")
    if not any(BREAKING.search(m.strip()) for m in messages):
        fail(
            "vectors changed or removed: " + ", ".join(changed) + ". Vectors have no common shape, so any change "
            "besides `description` counts as altering `expected`; mark a commit breaking (`feat!:` or a "
            "`BREAKING CHANGE:` footer) so release-please cuts a major release."
        )


SESSION = re.compile(r"claude\.ai/code/session")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
ALLOWED_EMAIL = re.compile(r"^noreply@anthropic\.com$|noreply\.github\.com$")


# Published by others, whose licenses keep their notices and whose data holds public addresses.
THIRD_PARTY = ["lookups/recog", "vectors/lookups/rfc7208"]


def check_private(base):
    ours = [f":(exclude){path}" for path in THIRD_PARTY]
    added = [l[1:] for l in git("diff", "-U0", f"{base}...HEAD", "--", ".", *ours).splitlines() if l.startswith("+") and not l.startswith("+++")]
    for i, msg in enumerate(git("log", "--format=%B%x00", f"{base}..HEAD").split("\0")):
        added += [f"(commit message) {l}" for l in msg.splitlines()]
    for line in added:
        if SESSION.search(line):
            fail(f"session link: {line.strip()[:120]}")
        for email in EMAIL.findall(line):
            if not ALLOWED_EMAIL.search(email):
                fail(f"email address: {line.strip()[:120]}")


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else None
    check_json()
    check_vector_names()
    check_themes()
    check_links()
    if base:
        check_breaking(base)
        check_private(base)
    for e in errors:
        print(f"::error::{e}")
    print(f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
