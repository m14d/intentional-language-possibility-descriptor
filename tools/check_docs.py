#!/usr/bin/env python3
"""Check documentation structure; this is not an ILPD conformance test."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "README.md", "CONTRIBUTING.md", "DECISIONS.md", "OPEN-QUESTIONS.md",
    "ROADMAP.md", "GOVERNANCE.md", "SECURITY.md", "CODE_OF_CONDUCT.md",
    "RFC-0001-ILPD.md", "RFC-0002-SOM.md", "RFC-0003-LANGUAGE.md",
    "RFC-0004-PROTOCOL.md", "RFC-0005-ELEMENTS.md", "RFC-0006-COMPOSITION.md",
    "RFC-0007-CSS.md", "RFC-0008-RUNTIME.md", "RFC-0009-AI-AGENT.md",
    "RFC-0010-SECURITY.md", "RFC-0011-CHROMIUM.md", "RFC-0012-MCP.md",
}
NORMATIVE = r"\b(?:MUST NOT|MUST|SHOULD NOT|SHOULD|MAY)\b"


def git_files():
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], cwd=ROOT,
        capture_output=True, text=True, check=False,
    )
    if result.returncode or Path(result.stdout.strip()).resolve() != ROOT:
        return None
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT,
        capture_output=True, check=True,
    )
    return [Path(name.decode("utf-8")) for name in result.stdout.split(b"\0") if name]


def forbidden(path):
    return (
        path.name.lower() == "agents.md"
        or any(part in {".idea", ".vscode", ".aws", ".codex", ".agents"} for part in path.parts)
        or path.name == ".DS_Store"
        or (path.name.startswith(".env") and path.name != ".env.example")
        or path.suffix in {".pem", ".key"}
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-git", action="store_true", help="Require a Git index (CI)")
    args = parser.parse_args()
    errors = []
    tracked = git_files()
    if tracked is None:
        if args.require_git:
            errors.append("No Git repository rooted in this project; tracked-file checks cannot run.")
        else:
            print("NOTE: No Git index; tracked-file exclusion is not verified.")
    else:
        errors.extend(f"Forbidden tracked file: {path}" for path in tracked if forbidden(path))

    inventories = {
        lang: {str(p.relative_to(ROOT / lang)) for p in (ROOT / lang).rglob("*") if p.is_file()}
        for lang in ("fr", "en")
    }
    if inventories["fr"] != inventories["en"]:
        errors.append(f"FR/EN file mismatch: {sorted(inventories['fr'] ^ inventories['en'])}")
    for lang in ("fr", "en"):
        for missing in EXPECTED - inventories[lang]:
            errors.append(f"Missing required document: {lang}/{missing}")

    parsed_json = {}
    markdown_files = [ROOT / "README.md", ROOT / "LICENSE.md"]
    for folder in ("fr", "en", ".github"):
        markdown_files.extend((ROOT / folder).rglob("*.md"))
    for path in markdown_files:
        if not path.exists():
            errors.append(f"Missing document: {path.relative_to(ROOT)}")
            continue
        content = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(ROOT))
        if len(re.findall(r"^```", content, re.M)) % 2:
            errors.append(f"Unclosed code fence: {rel}")
        blocks = re.findall(r"^```json\s*\n(.*?)^```\s*$", content, re.M | re.S)
        parsed_json[rel] = []
        for index, block in enumerate(blocks, 1):
            try:
                parsed_json[rel].append(json.loads(block))
            except json.JSONDecodeError as error:
                errors.append(f"Invalid JSON example {index} in {rel}: {error}")
        prose = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", content, flags=re.M | re.S)
        for link in re.findall(r"\[[^\]]*\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", prose):
            target = urlsplit(link.strip("<>"))
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = (path.parent / unquote(target.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"Broken or outside-repository link in {rel}: {link}")
            elif tracked is not None and resolved.is_file() and resolved.relative_to(ROOT) not in tracked:
                errors.append(f"Link targets an untracked file in {rel}: {link}")

    for name in sorted(inventories["fr"] & inventories["en"]):
        if not name.endswith(".md"):
            continue
        fr = (ROOT / "fr" / name).read_text(encoding="utf-8")
        en = (ROOT / "en" / name).read_text(encoding="utf-8")
        signatures = {
            "heading levels": lambda text: re.findall(r"^(#{1,6}) ", text, re.M),
            "numbered sections": lambda text: re.findall(r"^## (\d+(?:\.\d+)*)[. —]", text, re.M),
            "normative terms": lambda text: Counter(re.findall(NORMATIVE, text)),
            "decision identifiers": lambda text: re.findall(r"^\| (D-\d+) \|", text, re.M),
            "question identifiers": lambda text: re.findall(r"^## (Q-\d+)", text, re.M),
        }
        for label, signature in signatures.items():
            if signature(fr) != signature(en):
                errors.append(f"FR/EN {label} differ: {name}")
        if parsed_json.get(f"fr/{name}") != parsed_json.get(f"en/{name}"):
            errors.append(f"FR/EN JSON examples differ: {name}")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"Documentation checks passed: {len(inventories['fr'])} matching documents per language.")
    print("Human technical/translation review, external links and GitHub settings remain separate checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
