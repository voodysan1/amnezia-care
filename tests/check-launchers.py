#!/usr/bin/env python3
"""Static regression check: no launchers should request hosts repair by default."""
import base64
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
launcher = (root / "Start.cmd").read_text(encoding="utf-8").strip()
installer = (root / "Install-AmneziaCare.ps1").read_text(encoding="utf-8")
assert re.search(r'Care\.ps1"\s+-DiagnoseOnly\b', launcher), "Start.cmd must explicitly request diagnostics"
payload = re.search(r"\(Join-Path \$destination 'Start\.cmd'\), \[Convert\]::FromBase64String\('([A-Za-z0-9+/=]+)'\)\)", installer)
assert payload, "Embedded launcher missing"
assert base64.b64decode(payload.group(1)).decode("utf-8").strip() == launcher, "Embedded launcher differs"
assert re.search(r"& \(Join-Path \$destination 'Care\.ps1'\) -DiagnoseOnly\b", installer), "Installer must explicitly request diagnostics"
print("PASS: launcher and installer request diagnostics; embedded launcher matches.")
