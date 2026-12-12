#!/usr/bin/env python3
"""Helper CLI to validate target account metadata and scaffold POV Mutual Success Plans."""

import sys
from pathlib import Path
import yaml


def load_account(account_name: str) -> dict:
    yaml_path = Path(__file__).parent.parent / "accounts" / "target_accounts.yaml"
    data = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
    for acct in data.get("accounts", []):
        if acct["name"].lower() == account_name.lower():
            return acct
    raise ValueError(f"Account '{account_name}' not found in target_accounts.yaml")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python scripts/generate_brief.py '<Account Name>'")
        sys.exit(1)

    account = load_account(sys.argv[1])
    template_path = Path(__file__).parent.parent / "templates" / "pov_msp_template.md"
    template = template_path.read_text(encoding="utf-8")

    output = (
        template.replace("{{ACCOUNT_NAME}}", account["name"])
        .replace("{{CLOUD_STACK}}", " / ".join(account["cloud_stack"]))
        .replace("{{ECONOMIC_BUYER}}", "Group CIO / CTO (TBC in Discovery)")
        .replace("{{CISO_OWNER}}", "Group CISO / Head of AppSec")
        .replace("{{TECH_CHAMPION}}", "VP Platform Engineering")
        .replace("{{BASELINE_PR_TIME}}", "4.2 days average")
    )

    out_dir = Path(__file__).parent.parent / "output"
    out_dir.mkdir(exist_ok=True)
    slug = account["name"].lower().replace(" ", "_")
    out_file = out_dir / f"{slug}_msp.md"
    out_file.write_text(output, encoding="utf-8")
    print(f"Generated Mutual Success Plan: {out_file}")


if __name__ == "__main__":
    main()
