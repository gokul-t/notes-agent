#!/usr/bin/env python3
"""Install or update the portable skill without replacing local changes."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile


def digest(content):
    return hashlib.sha256(content).hexdigest()


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".notes-agent-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(content)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", required=True, type=Path)
    parser.add_argument("--index", required=True, type=Path)
    parser.add_argument("--apply", action="store_true", help="apply the plan; default is preview")
    args = parser.parse_args()

    vault = args.vault.expanduser().resolve()
    index = args.index.expanduser()
    if not index.is_absolute():
        index = vault / index
    index = index.resolve()
    if not vault.is_dir() or not (vault / "AGENTS.md").is_file() or not index.is_file():
        raise ValueError("The vault, its AGENTS.md, and the assistant index must already exist.")
    if not index.is_relative_to(vault):
        raise ValueError("The assistant index must be inside the vault.")
    if any(c in str(path) for path in (vault, index) for c in ("`", "\n", "\r")):
        raise ValueError("Vault and index paths cannot contain backticks or newlines.")

    home = Path.home()
    copilot_home = Path(os.environ.get("COPILOT_HOME") or home / ".copilot").expanduser()
    skill_dir = copilot_home / "skills" / "notes-agent"
    skill = skill_dir / "SKILL.md"
    state_path = copilot_home / "notes-agent" / "skill-setup.json"
    link = home / ".claude" / "skills" / "notes-agent"
    template = (Path(__file__).parent / "templates" / "SKILL.md").read_text()
    desired = template.replace("<VAULT_ROOT>", str(vault)).replace("<ASSISTANT_INDEX>", str(index)).encode()
    binding = {"vault": str(vault), "index": str(index)}

    if skill_dir.is_symlink() or skill.is_symlink() or state_path.is_symlink():
        raise ValueError("The Copilot skill directory, skill file, or state file is a symlink; inspect it manually.")
    state = None
    if state_path.exists():
        try:
            state = json.loads(state_path.read_text())
            if not isinstance(state, dict) or state.get("version") != 1 or not isinstance(state.get("sha256"), str):
                raise ValueError
        except (OSError, ValueError):
            raise ValueError("The skill setup state is unreadable or invalid; inspect it manually.")
        if state.get("binding") != binding:
            raise ValueError("The installed skill is bound to another vault or index; inspect it manually.")

    current = skill.read_bytes() if skill.is_file() else None
    if skill.exists() and current is None:
        raise ValueError("The skill path exists but is not a regular file.")
    if current == desired:
        action = "unchanged"
    elif current is None:
        action = "create"
    elif state and digest(current) == state["sha256"]:
        action = "update"
    else:
        raise ValueError("The existing skill has local changes or is unmanaged; inspect it before updating.")

    if os.path.lexists(link):
        if not link.is_symlink() or link.resolve() != skill_dir.resolve():
            raise ValueError("The Claude skill location already exists and points elsewhere; inspect it manually.")
        link_action = "unchanged"
    else:
        link_action = "create"
    new_state = {"version": 1, "binding": binding, "sha256": digest(desired)}
    state_action = "unchanged" if state == new_state else "record"
    print(f"Skill: {action}; shared link: {link_action}; setup state: {state_action}")
    if not args.apply:
        print("Preview only; pass --apply to make these changes.")
        return

    if action != "unchanged":
        atomic_write(skill, desired)
    if link_action == "create":
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(skill_dir, target_is_directory=True)
    if state_action != "unchanged":
        atomic_write(state_path, (json.dumps(new_state, indent=2, sort_keys=True) + "\n").encode())


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as error:
        print(f"Conflict: {error}", file=sys.stderr)
        sys.exit(1)
