"""Read-only preflight run inside the task container. No task identifiers or keys."""

import ast
import json
import os
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree


def inspect_output(path):
    item = Path(path)
    if not item.is_file():
        return "missing file"
    if item.stat().st_size == 0:
        return "empty file"
    suffix = item.suffix.lower()
    if suffix in {".xlsx", ".docx", ".pptx", ".zip"}:
        with zipfile.ZipFile(item) as bundle:
            entries = bundle.infolist()
            if not any(not entry.is_dir() for entry in entries):
                return "empty archive"
            roots = {".docx": "word/document.xml", ".xlsx": "xl/workbook.xml",
                     ".pptx": "ppt/presentation.xml"}
            if suffix in roots:
                root = roots[suffix]
                if root not in bundle.namelist():
                    return "missing " + root
                if bundle.getinfo(root).file_size <= 8_000_000:
                    ElementTree.fromstring(bundle.read(root))
            if len(entries) <= 4096 and sum(e.file_size for e in entries) <= 32_000_000:
                bad = bundle.testzip()
                if bad:
                    return "unreadable archive member"
    elif suffix in {".py", ".json"} and item.stat().st_size <= 4_000_000:
        raw = item.read_bytes()
        if suffix == ".py":
            ast.parse(raw)
        else:
            json.loads(raw)
    elif suffix == ".pdf":
        with item.open("rb") as source:
            if b"%PDF-" not in source.read(1024):
                return "missing PDF header"
            source.seek(max(0, item.stat().st_size - 2048), os.SEEK_SET)
            if b"%%EOF" not in source.read():
                return "missing PDF trailer"
    return None


def check(paths):
    failures = {}
    for path in paths:
        try:
            reason = inspect_output(path)
        except (ValueError, KeyError, OSError, EOFError, RuntimeError, SyntaxError,
                zipfile.BadZipFile, ElementTree.ParseError) as error:
            reason = type(error).__name__
        if reason:
            failures[path] = reason
    return failures


if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1:])))
