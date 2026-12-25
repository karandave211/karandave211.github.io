#!/usr/bin/env python3
"""Verify that each editable research field is present and used by the matching template."""
import argparse
import json
import re
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
root=parser.parse_args().root
data=json.loads((root/"_data/research_content.json").read_text())
for variant in ("marketing","ev"):
    template=(root/f"_includes/research/{variant}-body.html").read_text()
    refs=re.findall(r"\{\{ include\.copy\.(\w+)\.(\w+) \| escape \}\}",template)
    fields={(section,key) for section,values in data[variant].items() for key,value in values.items() if isinstance(value,str)}
    assert len(refs)==len(set(refs)), f"Duplicate template field: {variant}"
    assert set(refs)==fields, f"{variant}: missing/extra/non-text fields {set(refs)^fields}"
    print(f"{variant}: {len(fields)} editable text fields match template")
print("Research content and template contract passed.")
