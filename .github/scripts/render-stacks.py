#!/usr/bin/env python3
"""Render every roles/*/templates/*-stack*.j2 with config.yml values so CI can
validate the result with `docker compose config`.

Variables missing from config.yml (vaulted secrets, ansible facts) render as
their own name, which keeps the output valid without needing the vault password.
"""
import pathlib
import re
import sys

import jinja2
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
STACK_NAME = re.compile(r"^[\w-]+-stack\d*\.j2$")


class NameUndefined(jinja2.Undefined):
    def __str__(self):
        return self._undefined_name or "undefined"


def load_vars(env):
    raw = yaml.safe_load((ROOT / "config.yml").read_text()) or {}
    values = {k: v for k, v in raw.items() if isinstance(k, str)}
    # config.yml values may reference other variables, e.g. "/home/{{ansible_user}}/"
    for _ in range(3):
        values = {
            k: env.from_string(v).render(values) if isinstance(v, str) else v
            for k, v in values.items()
        }
    return values


def main(out_dir):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(str(ROOT)),
        undefined=NameUndefined,
        keep_trailing_newline=True,
    )
    values = load_vars(env)

    failed = False
    templates = sorted(
        p for p in ROOT.glob("roles/*/templates/*.j2") if STACK_NAME.match(p.name)
    )
    for path in templates:
        rel = path.relative_to(ROOT).as_posix()
        try:
            rendered = env.get_template(rel).render(values)
            yaml.safe_load(rendered)
        except (jinja2.TemplateError, yaml.YAMLError) as exc:
            print(f"::error file={rel}::{exc}")
            failed = True
            continue
        target = out / f"{path.parts[-3]}--{path.stem}.yml"
        target.write_text(rendered)
        print(f"rendered {rel}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "rendered-stacks"))
