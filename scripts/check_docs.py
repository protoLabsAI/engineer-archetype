#!/usr/bin/env python3
"""The docs must describe the bundle that exists: every member, every recommended setting, every link.

Coverage only. Whether a description is right is still a human's job. Needs PyYAML.
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def first_cells(page: str) -> set[str]:
    return set(re.findall(r"^\| `([\w.]+)` \|", (DOCS / page).read_text(), re.M))


def leaves(node: dict, prefix: str = "") -> set[str]:
    out: set[str] = set()
    for key, value in node.items():
        out |= leaves(value, f"{prefix}{key}.") if isinstance(value, dict) else {prefix + key}
    return out


def main() -> int:
    source = (ROOT / "protoagent.bundle.yaml").read_text()
    bundle = yaml.safe_load(source)
    problems = []
    for page, expected in (
        ("whats-inside.md", {p["id"] for p in bundle["plugins"]}),
        ("configuration.md", leaves(bundle["config"])),
    ):
        found = {c for c in first_cells(page) if c not in {"read", "run", "off"}}
        problems += [f"docs/{page} is missing `{x}`" for x in sorted(expected - found)]
        problems += [f"docs/{page} lists `{x}`, which the bundle doesn't have" for x in sorted(found - expected)]

    # The minimum version lives in a comment: bundles have no field for it. It is not
    # `verified_against`, which moves on every re-check.
    floor = re.search(r"CORE FLOOR\W+protoAgent >= ([\d.]+\d)", source)
    floor = floor.group(1) if floor else "(no CORE FLOOR line)"
    if f"protoAgent {floor} or later" not in (DOCS / "install.md").read_text():
        problems.append(f"docs/install.md doesn't name protoAgent {floor}, the manifest's CORE FLOOR")

    pages = {p.name for p in DOCS.glob("*.md")} - {"README.md"}
    for index, prefix in ((ROOT / "README.md", "docs/"), (DOCS / "README.md", "")):
        text = index.read_text()
        problems += [f"{index.relative_to(ROOT)} doesn't list {p}" for p in sorted(pages) if f"]({prefix}{p})" not in text]
    for page in [ROOT / "README.md", *DOCS.glob("*.md")]:
        for target, anchor in re.findall(r'(?:\]\(|src=")(?![a-z]+:)([^)#"]*)(#[^)"]*)?[)"]', page.read_text()):
            dest = page.parent / target if target else page
            if not dest.exists():
                problems.append(f"{page.name} links to {target}, which doesn't exist")
            elif anchor and dest.suffix == ".md":
                heads = re.findall(r"^#+ (.+)$", dest.read_text(), re.M)
                slugs = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in heads}
                if anchor[1:] not in slugs:
                    problems.append(f"{page.name} links to {dest.name}{anchor}, which has no such heading")

    print("\n".join(problems) or "docs match the bundle")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
