#!/usr/bin/env python3
"""Turns Rapid7's Recog fingerprints into the two files beside this script (rules/services.md).

    lookups/recog/update.py <a checkout of https://github.com/rapid7/recog>

Writes the patterns an app ships, and Recog's own examples for its tests.
"""
import base64
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

# What the app reads from a service: the Recog file that names the software behind it.
FAMILIES = {
    "ssh": "ssh_banners", "ftp": "ftp_banners", "smtp": "smtp_banners", "imap": "imap_banners",
    "pop": "pop_banners", "mysql": "mysql_banners", "http": "http_servers", "title": "html_title",
    "realm": "http_wwwauth", "rtsp": "rtsp_servers", "telnet": "telnet_banners",
}
# A nested repeat that takes ICU, the regular expressions of Apple's platforms, too long on Recog's own example.
REWRITTEN = {"(.+)* http": ".* http"}
# This repository holds no email addresses (.github/scripts/spec_checks.py), a few of which are in Recog.
ADDRESS = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
KEPT = ["service.vendor", "service.product", "service.version", "os.vendor", "os.product", "os.version", "hw.vendor", "hw.product"]

root = pathlib.Path(__file__).resolve().parent
recog = pathlib.Path(sys.argv[1])
patterns, examples = {}, {}
for family, name in FAMILIES.items():
    patterns[family], examples[family] = [], []
    for f in ET.parse(recog / "xml" / f"{name}.xml").getroot().iter("fingerprint"):
        pattern = f.get("pattern")
        if ADDRESS.search(pattern):
            continue
        i = len(patterns[family])
        for old, new in REWRITTEN.items():
            pattern = pattern.replace(old, new)
        entry = {"pattern": pattern}
        flags = (f.get("flags") or "").split(",")
        if "REG_ICASE" in flags:
            entry["ignoreCase"] = True
        if "REG_MULTILINE" in flags:
            entry["multiline"] = True
        # A value such as "{hw.model} Firmware" needs the values it names.
        named = {n for p in f.iter("param") if p.get("name") in KEPT for n in re.findall(r"{([^}]+)}", p.get("value") or "")}
        for p in f.iter("param"):
            if p.get("name") in KEPT or p.get("name") in named:
                # Position 0 is a fixed value; any other is a capture group.
                pos = int(p.get("pos"))
                entry.setdefault("groups" if pos else "values", {})[p.get("name")] = pos or p.get("value")
        patterns[family].append(entry)
        for e in f.iter("example"):
            text = e.text or ""
            if e.get("_encoding") == "base64":
                text = base64.b64decode(text).decode("utf-8", "replace")
            elif e.get("_filename"):
                continue
            if ADDRESS.search(text):
                continue
            examples[family].append({"index": i, "text": text, "expected": {k: v for k, v in e.attrib.items() if k in KEPT}})

for path, data in [("patterns.json", patterns), ("examples.json", examples)]:
    lines = [f' "{k}": [\n' + ",\n".join("  " + json.dumps(e, ensure_ascii=False, sort_keys=True) for e in v) + "\n ]" for k, v in data.items()]
    (root / path).write_text("{\n" + ",\n".join(lines) + "\n}\n")
