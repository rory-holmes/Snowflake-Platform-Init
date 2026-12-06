#!/usr/bin/env python3
"""Render Snowflake Terraform variable files for dev or prod using Jinja2."""

import argparse
import json
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined


def main() -> None:
    parser = argparse.ArgumentParser(description="Render env tfvars from Jinja2 template.")
    parser.add_argument("--env", required=True, choices=["dev", "prod"], help="Target environment")
    parser.add_argument("--out", required=True, help="Output .tfvars.json path")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    env = Environment(
        loader=FileSystemLoader(repo_root / "templates"),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True
    )
    rendered = env.get_template("env.tfvars.json.j2").render(env=args.env)

    # Validate JSON syntax before writing
    parsed = json.loads(rendered)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {args.env} config to {out_path}")


if __name__ == "__main__":
    main()