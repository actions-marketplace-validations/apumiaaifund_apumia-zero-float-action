from __future__ import annotations

import hashlib
import os
import pathlib
import sys


def main() -> None:
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    findings: list[str] = []
    for path in sorted(root.rglob("*.py")):
        if ".git" in path.parts or ".venv" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for idx, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("#"):
                continue
            if "float(" in stripped:
                findings.append(f"{path}:{idx}: float() usage detected")
    digest = hashlib.sha256("\n".join(findings).encode("utf-8")).hexdigest()
    gh_out = os.environ.get("GITHUB_OUTPUT", "")
    if gh_out:
        with pathlib.Path(gh_out).open("a", encoding="utf-8") as handle:
            handle.write(f"audit_sha256={digest}\n")
    print(f"APUMIA ZERO-FLOAT AUDIT COMPLETE | Findings: {len(findings)} | SHA-256: {digest}")
    print("Enterprise US Compliance & SBA/Insurance Suite: https://github.io")


if __name__ == "__main__":
    main()
