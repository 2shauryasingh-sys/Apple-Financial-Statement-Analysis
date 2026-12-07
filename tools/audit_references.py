"""Read private Office references without modifying them; keep outputs private."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import openpyxl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("references", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    inventory = []
    for path in sorted(args.references.iterdir()):
        if not path.is_file():
            continue
        before = hashlib.sha256(path.read_bytes()).hexdigest()
        item = {"file": path.name, "sha256": before}
        if path.suffix == ".xlsx":
            formulas = openpyxl.load_workbook(path, data_only=False)
            cached = openpyxl.load_workbook(path, data_only=True)
            sheets = {}
            for sheet in formulas:
                cells = {}
                for row in sheet:
                    for cell in row:
                        if cell.value is not None:
                            cells[cell.coordinate] = {
                                "value": cell.value,
                                "cached": cached[sheet.title][cell.coordinate].value,
                                "format": cell.number_format,
                            }
                sheets[sheet.title] = {"rows": sheet.max_row, "cols": sheet.max_column,
                    "cells": cells, "merged": list(map(str, sheet.merged_cells.ranges))}
            item["sheets"] = sheets
            formulas.close()
            cached.close()
        elif path.suffix == ".docx":
            with ZipFile(path) as archive:
                root = ET.fromstring(archive.read("word/document.xml"))
                ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
                text = "\n".join("".join(p.itertext()) for p in root.findall(".//w:p", ns))
                (args.output / (path.stem + ".txt")).write_text(text, encoding="utf-8")
                item["paragraphs"] = len(root.findall(".//w:p", ns))
                item["embedded_images"] = len([n for n in archive.namelist() if n.startswith("word/media/")])
        elif path.suffix == ".md":
            (args.output / path.name).write_bytes(path.read_bytes())
        assert hashlib.sha256(path.read_bytes()).hexdigest() == before, path.name
        inventory.append(item)
    (args.output / "inventory.json").write_text(json.dumps(inventory, default=str, indent=2), encoding="utf-8")
    for item in inventory:
        print(item["file"], [(k, len(v["cells"])) for k, v in item.get("sheets", {}).items()],
              "paragraphs", item.get("paragraphs"), "images", item.get("embedded_images"))


if __name__ == "__main__":
    main()
