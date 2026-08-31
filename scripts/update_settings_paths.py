#!/usr/bin/env python3
"""Render the tracked settings template into the user's Claude Code settings.

The template at ``templates/user-settings.json`` uses ``${HOME}`` placeholders so
it stays machine-independent in git. This script expands them and writes the
result to ``~/.claude/settings.json``.

Two properties matter here, and both were violated by the earlier version of
this script:

1. The template is never modified. It is read-only input, so a checkout stays
   clean no matter how often you run this.
2. The template does not live under ``.claude/``. Claude Code loads every
   ``.claude/settings.json`` it finds, so a template parked there was also a
   live config file -- its hooks ran on top of the user-level ones, and the two
   copies drifted apart.

Usage:
    python scripts/update_settings_paths.py            # preview the diff
    python scripts/update_settings_paths.py --apply    # write it out
    python scripts/update_settings_paths.py --apply --output ~/somewhere.json
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATE = REPO_ROOT / "templates" / "user-settings.json"
DEFAULT_OUTPUT = Path("~/.claude/settings.json")


def substitute_home(obj: Any, home_dir: str) -> Any:
    """Recursively replace ``${HOME}`` in every string within a JSON value."""
    if isinstance(obj, dict):
        return {key: substitute_home(val, home_dir) for key, val in obj.items()}
    if isinstance(obj, list):
        return [substitute_home(item, home_dir) for item in obj]
    if isinstance(obj, str):
        return obj.replace("${HOME}", home_dir)
    return obj


def render(template_path: Path, home_dir: str, existing: dict[str, Any]) -> tuple[str, list[str]]:
    """Render the template, keeping top-level keys the template does not declare.

    The template is the public, shareable subset of the settings. Anything that
    describes this machine or this organisation -- ``autoMode`` above all, whose
    ``environment`` block spells out internal domains and services -- must not be
    committed to a repository with a public remote, so it lives only in the local
    settings file. A plain overwrite would delete it on every run.

    Keys the template *does* declare are authoritative: the template wins, so
    removing a hook there removes it here. Returns the rendered JSON and the
    names of the local-only keys that were preserved.
    """
    settings = substitute_home(json.loads(template_path.read_text()), home_dir)
    preserved = [key for key in existing if key not in settings]
    merged = {**settings, **{key: existing[key] for key in preserved}}
    # ensure_ascii=False keeps em dashes and other prose punctuation readable
    # instead of rewriting the autoMode rules into — escapes.
    return json.dumps(merged, indent=2, ensure_ascii=False) + "\n", preserved


def resolve_output(output: Path) -> Path:
    """Expand ``~`` and follow symlinks so we back up the file we overwrite.

    ``~/.claude/settings.json`` is often a symlink into a dotfiles checkout.
    Writing through it would silently rewrite the link target, so resolve it
    first and report the real destination.
    """
    expanded = output.expanduser()
    return expanded.resolve() if expanded.exists() else expanded


def show_diff(current: str, rendered: str, destination: Path) -> bool:
    """Print a unified diff. Returns True when the file would change."""
    diff = list(
        difflib.unified_diff(
            current.splitlines(keepends=True),
            rendered.splitlines(keepends=True),
            fromfile=f"{destination} (current)",
            tofile=f"{destination} (rendered)",
        )
    )
    if not diff:
        print(f"{destination} is already up to date.")
        return False
    sys.stdout.writelines(diff)
    return True


def back_up(destination: Path) -> Path:
    """Copy the existing settings aside, timestamped so nothing is clobbered."""
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = destination.with_name(f"{destination.name}.backup-{stamp}")
    shutil.copy2(destination, backup)
    return backup


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render the tracked settings template into the user's Claude Code settings."
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="write the rendered settings; without this the script only previews the diff",
    )
    parser.add_argument(
        "--template",
        type=Path,
        default=DEFAULT_TEMPLATE,
        help=f"template to render (default: {DEFAULT_TEMPLATE})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"destination settings file (default: {DEFAULT_OUTPUT})",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if not args.template.exists():
        print(f"Error: template not found: {args.template}", file=sys.stderr)
        return 1

    destination = resolve_output(args.output)
    if destination != args.output.expanduser():
        print(f"Note: {args.output} resolves to {destination}")

    current = destination.read_text() if destination.exists() else ""
    existing = json.loads(current) if current.strip() else {}

    rendered, preserved = render(args.template, os.path.expanduser("~"), existing)
    if preserved:
        print(f"Keeping local-only settings: {', '.join(preserved)}")

    if not show_diff(current, rendered, destination):
        return 0

    if not args.apply:
        print(f"\nDry run. Re-run with --apply to write {destination}.")
        return 0

    if destination.exists():
        print(f"\nBacked up existing settings to {back_up(destination)}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(rendered)
    print(f"Wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
