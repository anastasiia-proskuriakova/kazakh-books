#!/usr/bin/env python3
"""Validates catalog.json and the book files it references."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = {"A1", "A2", "B1", "B2", "C1"}
LICENSES = {"public-domain", "CC0", "CC-BY", "CC-BY-SA"}
REQUIRED = ["id", "title", "author", "level", "description", "kz", "kzSource", "license", "added"]
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def read_lines(rel_path, errors, where):
    path = ROOT / rel_path
    if not path.is_file():
        errors.append(f"{where}: файл не найден: {rel_path}")
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{where}: {rel_path} не в UTF-8")
        return None
    lines = text.splitlines()
    if any(not line.strip() for line in lines):
        errors.append(f"{where}: в {rel_path} есть пустые строки")
    return [line for line in lines if line.strip()]


def main():
    errors = []
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    if catalog.get("version") != 1:
        errors.append("catalog.json: version должен быть 1")
    books = catalog.get("books")
    if not isinstance(books, list):
        print("catalog.json: books должен быть массивом")
        return 1

    seen = set()
    for i, book in enumerate(books):
        where = f"books[{i}] ({book.get('id', '?')})"
        for key in REQUIRED:
            if not book.get(key):
                errors.append(f"{where}: нет поля {key}")
        book_id = book.get("id", "")
        if not ID_RE.match(book_id):
            errors.append(f"{where}: id должен быть латиницей через дефис")
        if book_id in seen:
            errors.append(f"{where}: повторяющийся id")
        seen.add(book_id)
        if book.get("level") not in LEVELS:
            errors.append(f"{where}: level должен быть одним из {sorted(LEVELS)}")
        if book.get("license") not in LICENSES:
            errors.append(f"{where}: license должен быть одним из {sorted(LICENSES)}")
        if not DATE_RE.match(book.get("added", "")):
            errors.append(f"{where}: added должен быть в формате ГГГГ-ММ-ДД")

        for key in ("kz", "ru"):
            rel = book.get(key)
            if rel and not rel.startswith(f"books/{book_id}/"):
                errors.append(f"{where}: {key} должен лежать в books/{book_id}/")

        kz = read_lines(book["kz"], errors, where) if book.get("kz") else None
        if book.get("ru"):
            if not book.get("ruSource"):
                errors.append(f"{where}: для перевода нужен ruSource")
            ru = read_lines(book["ru"], errors, where)
            if kz is not None and ru is not None and len(kz) != len(ru):
                errors.append(f"{where}: в kk.txt {len(kz)} абзацев, в ru.txt {len(ru)} — должно совпадать")
        if kz is not None and not kz:
            errors.append(f"{where}: kk.txt пустой")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(books)} книг")
    return 0


if __name__ == "__main__":
    sys.exit(main())
