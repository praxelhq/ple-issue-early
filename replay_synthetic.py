"""Replay the published constructed cases with the submitted checker modules."""
import argparse
import json
import sys
import tempfile
import zipfile
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("entry", type=Path, help="A checkout of the submitted harness")
parser.add_argument("cases", type=Path, help="Folder holding the two published JSON files")
args = parser.parse_args()
sys.path.insert(0, str(args.entry.resolve()))
from handoff import check
from outputs import requested_paths


def controlled_cases(root):
    path = root / "schedule.xlsx"
    cases = []

    def measure(label, usable):
        cases.append({"case": label, "usable": usable, "exists": path.is_file(),
                      "nonempty": path.is_file() and path.stat().st_size > 0,
                      "format_check": not check([str(path)])})

    measure("No file at requested path", False)
    (root / "draft.xlsx").write_text("output at wrong path")
    measure("Only a draft at another path", False)
    path.touch()
    measure("Zero-byte file", False)
    path.write_text("Excel export complete")
    measure("Text with spreadsheet extension", False)
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("notes.txt", "draft")
    measure("ZIP with no workbook part", False)
    import openpyxl
    book = openpyxl.Workbook()
    sheet = book.active
    sheet.append(["power (kW)", "hours", "energy (kWh)"])
    sheet.append([4, 6, 24])
    book.save(path)
    clean = path.read_bytes()
    path.write_bytes(clean[:len(clean) // 2])
    measure("Interrupted save", False)
    path.write_bytes(clean)
    measure("Readable workbook, 4 kW for 6 h = 24 kWh", True)
    sheet["C2"] = 24000
    book.save(path)
    measure("Readable workbook, energy overstated 1000 times", False)
    return cases


with tempfile.TemporaryDirectory() as tmp:
    observed = controlled_cases(Path(tmp))
expected = json.loads((args.cases / "constructed-workbooks.json").read_text())
assert observed == expected, "Controlled workbook results differ"
for row in json.loads((args.cases / "constructed-work-orders.json").read_text()):
    declared = set(row["declared"])
    anchored = declared | set(requested_paths(row["brief"]))
    assert declared.issubset(row["saved"]) == row["declaration_pass"]
    assert anchored.issubset(row["saved"]) == row["anchored_pass"]
print("Reproduced the workbook and work-order checks.")
