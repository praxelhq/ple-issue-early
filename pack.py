"""Build a requested ZIP from an explicit list of finished files in the task."""
import json
import os
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


def pack(target, members):
    target = Path(target)
    if target.suffix.lower() != ".zip" or not 1 <= len(members) <= 128:
        raise ValueError("Choose a ZIP destination and 1 to 128 files")
    sources = {}
    for entry in members:
        source = Path(entry["source"])
        name = PurePosixPath(entry["name"])
        if name.is_absolute() or ".." in name.parts or not name.parts or str(name) in sources:
            raise ValueError("Each archive name must be a distinct relative file path")
        if source.is_symlink() or not source.is_file() or source.resolve() == target.resolve():
            raise ValueError(f"Cannot package {source}")
        sources[str(name)] = source
    if sum(p.stat().st_size for p in sources.values()) > 96 * 1024**2:
        raise ValueError("Files exceed the packaging tool's 96 MiB limit")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as f:
        temporary = Path(f.name)
    try:
        with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, source in sources.items():
                archive.write(source, name)
        with zipfile.ZipFile(temporary) as archive:
            if archive.testzip() is not None:
                raise ValueError("Archive failed its read-back")
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)
    return list(sources)


if __name__ == "__main__":
    print(json.dumps(pack(sys.argv[1], json.loads(sys.argv[2]))))
