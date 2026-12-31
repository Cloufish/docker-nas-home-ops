#!/usr/bin/env python3
"""Check that swarm-apps.yml and roles/ agree, which the n8n "Swarm GitOps
Deploy" workflow relies on: it maps a changed roles/<name>/ to the play tagged
<name>, and only deploys plays that are not commented out.

Fails when an active play's tag has no role of that name, or a role has no play
at all (active or commented out), so a new role isn't silently never deployed.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]

text = (ROOT / "swarm-apps.yml").read_text()
active = set(re.findall(r"^  tags: ([a-z0-9-]+)\s*$", text, re.M))
commented = set(re.findall(r"^#\s+tags: ([a-z0-9-]+)\s*$", text, re.M))
roles = {p.name for p in (ROOT / "roles").iterdir() if (p / "tasks").is_dir()}

errors = []
for tag in sorted(active - roles):
    errors.append(f"swarm-apps.yml: play tagged '{tag}' has no roles/{tag}/ (GitOps can't map changes to it)")
for role in sorted(roles - active - commented):
    errors.append(f"roles/{role}/ has no play in swarm-apps.yml, so it is never deployed")

for e in errors:
    print(f"::error file=swarm-apps.yml::{e}")
print(f"{len(active)} active plays, {len(commented)} commented out, {len(roles)} roles")
sys.exit(1 if errors else 0)
