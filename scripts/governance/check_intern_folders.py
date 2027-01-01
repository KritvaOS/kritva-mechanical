#!/usr/bin/env python3
"""Fail when a pull request changes an intern folder that its author does not own.

Guarded: feasibility/interns/ and feasibility/concepts/. Owners may change anything.
Reads changed paths from stdin, one per line. It never runs pull request code.
"""
import argparse
import json
import re
import sys
from pathlib import Path

GUARDED = ("feasibility/interns/", "feasibility/concepts/")
# Only an owner changes these, even inside an intern's own folder.
OWNER_ONLY = re.compile(r"feasibility/interns/(MATRIX\.md|github-records\.json|INTERN-\d+/STATUS\.md)")


def allowed_prefixes(config, author):
    """Return the guarded prefixes that `author` may change."""
    prefixes = []
    for intern, entry in config["interns"].items():
        if author.lower() in (a.lower() for a in entry["accounts"]):
            prefixes.append(f"feasibility/interns/{intern}/")
            prefixes += [f"feasibility/concepts/{c}/" for c in entry["concepts"]]
    return tuple(prefixes)


def violations(config, author, paths):
    if author.lower() in (a.lower() for a in config["owners"]):
        return []
    allowed = allowed_prefixes(config, author)
    return [p for p in paths
            if p.startswith(GUARDED)
            and (OWNER_ONLY.fullmatch(p) or not (allowed and p.startswith(allowed)))]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", default=".github/intern-folders.json")
    parser.add_argument("--author", required=True)
    args = parser.parse_args(argv)
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    bad = violations(config, args.author, [l.strip() for l in sys.stdin if l.strip()])
    for path in bad:
        print(f"not allowed for {args.author}: {path}")
    print("intern folder check " + ("FAILED" if bad else "ok"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
