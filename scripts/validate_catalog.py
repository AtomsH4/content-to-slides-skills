#!/usr/bin/env python3
"""Check that bundled presentation assets match their catalog records."""

import hashlib
import json
import re
from pathlib import Path
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "content-to-slides"
CATALOG = SKILL / "references" / "templates.json"


def main() -> None:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    assert data["schema_version"] == 1
    ids = set()
    files = set()
    for item in data["templates"]:
        template_id = item["id"]
        assert template_id not in ids, f"duplicate id: {template_id}"
        ids.add(template_id)
        assert item["source_url"].startswith("https://github.com/")
        assert item["license_url"].startswith("https://")
        path = SKILL / item["file"]
        assert path.is_file(), f"missing: {path}"
        assert path not in files, f"duplicate file: {path}"
        files.add(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest == item["sha256"], f"checksum mismatch: {path.name}"
        try:
            with ZipFile(path) as package:
                assert package.testzip() is None, f"bad ZIP member: {path.name}"
                members = package.namelist()
                assert "ppt/presentation.xml" in members, f"not a presentation: {path.name}"
                if path.suffix == ".pptx":
                    slides = [p for p in members if re.fullmatch(r"ppt/slides/slide\d+\.xml", p)]
                    assert len(slides) == item["slides"], f"slide count changed: {path.name}"
                    native_text = sum(package.read(p).count(b"<a:t>") for p in slides)
                    assert native_text > 0, f"no editable text: {path.name}"
                else:
                    layouts = [p for p in members if re.fullmatch(r"ppt/slideLayouts/slideLayout\d+\.xml", p)]
                    assert len(layouts) == item["layouts"], f"layout count changed: {path.name}"
        except BadZipFile as exc:
            raise AssertionError(f"invalid PowerPoint file: {path.name}") from exc
        print(f"ok {template_id}")
    actual = set((SKILL / "assets" / "templates").iterdir())
    assert actual == files, "uncatalogued or missing template files"


if __name__ == "__main__":
    main()
