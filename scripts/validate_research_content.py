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

layouts=json.loads((root/"_data/research_layouts.json").read_text())
assert isinstance(layouts,dict) and set(layouts)<= {"marketing","ev"},"Unknown research layout variant"
for variant,cfg in layouts.items():
    assert isinstance(cfg,dict) and cfg.get("animation") in {"loop","once","off"},f"Invalid animation: {variant}"
    sections=cfg.get("sections")
    assert isinstance(sections,list) and 1<=len(sections)<=24,f"Invalid section count: {variant}"
    template=(root/f"_includes/research/{variant}-body.html").read_text()
    keys=dict(re.findall(r'<a href="#([^"]+)">\{\{ include.copy.navigation.(\w+) \| escape \}\}</a>',template))
    ids=set()
    for section in sections:
        assert isinstance(section,dict) and isinstance(section.get("id"),str),f"Invalid section: {variant}"
        sid=section["id"]; assert sid not in ids,f"Duplicate section ID: {sid}";ids.add(sid)
        assert section.get("design") in {"original","editorial","accent","compact"},f"Invalid design: {sid}"
        kind=section.get("kind")
        if kind=="existing":
            assert sid in keys and section.get("label_key")==keys[sid],f"Invalid existing section: {sid}"
        else:
            assert kind in {"callout","evidence","playbook"} and re.fullmatch(r"custom-[1-9][0-9]*",sid),f"Invalid added section: {sid}"
            fields=("title","text","heading_a","heading_b","text_b")
            assert all(isinstance(section.get(k),str) for k in fields),f"Invalid extra copy: {sid}"
            required=fields[:2] if kind=="callout" else fields
            assert all(section[k].strip() for k in required),f"Empty added section: {sid}"
print("Research layout contract passed.")
