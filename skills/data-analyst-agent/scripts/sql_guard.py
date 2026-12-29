#!/usr/bin/env python3
"""Refuse a query file that could change data. Standard library only.

  sql_guard.py FILE [FILE ...]

Comments (-- and /* */) and quoted strings are ignored. Any write or schema word outside them fails the file:
insert, update, delete, merge, upsert, drop, alter, create, truncate, grant, revoke, copy, call, do, vacuum, reindex.
"select ... for update" also fails: it takes row locks on a live database.
Exit 0 when every file is read-only, 1 when one is not, 2 on bad input.
"""
import pathlib
import re
import sys

FORBIDDEN = ("insert", "update", "delete", "merge", "upsert", "drop", "alter", "create", "truncate", "grant",
             "revoke", "copy", "call", "do", "vacuum", "reindex")
WORD = re.compile(r"\b(" + "|".join(FORBIDDEN) + r")\b", re.I)


def strip(sql: str) -> str:
    """Blank out comments and quoted text, keeping line breaks so line numbers stay true."""
    out, i, n = [], 0, len(sql)
    while i < n:
        two = sql[i:i + 2]
        if two == "--":
            j = sql.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i)); i = j
        elif two == "/*":
            j = sql.find("*/", i + 2)
            j = n if j < 0 else j + 2
            out.append(re.sub(r"[^\n]", " ", sql[i:j])); i = j
        elif sql[i] in "'\"":
            q = sql[i]; j = i + 1
            while j < n:
                if sql[j] == q and sql[j + 1:j + 2] == q:
                    j += 2
                    continue
                if sql[j] == q:
                    break
                j += 1
            j = min(j + 1, n)
            out.append(re.sub(r"[^\n]", " ", sql[i:j])); i = j
        elif sql[i] == "$" and re.match(r"\$[A-Za-z_]*\$", sql[i:]):
            tag = re.match(r"\$[A-Za-z_]*\$", sql[i:]).group(0)
            j = sql.find(tag, i + len(tag))
            j = n if j < 0 else j + len(tag)
            out.append(re.sub(r"[^\n]", " ", sql[i:j])); i = j
        else:
            out.append(sql[i]); i += 1
    return "".join(out)


def check(sql: str):
    problems = []
    for no, line in enumerate(strip(sql).splitlines(), 1):
        for m in WORD.finditer(line):
            problems.append(f"line {no}: '{m.group(1).lower()}' is not allowed in a read-only query")
    return problems


def main(argv=None):
    files = sys.argv[1:] if argv is None else argv
    if not files:
        print(__doc__, file=sys.stderr)
        return 2
    bad = 0
    for f in files:
        try:
            problems = check(pathlib.Path(f).read_text(encoding="utf-8"))
        except OSError as e:
            print(f"{f}: error: {e}", file=sys.stderr)
            return 2
        for p in problems:
            print(f"{f}: {p}")
        bad += bool(problems)
        if not problems:
            print(f"{f}: read-only")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
