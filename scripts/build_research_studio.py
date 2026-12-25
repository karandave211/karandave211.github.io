#!/usr/bin/env python3
"""Generate the offline Insights Studio section builder (excluded from public Jekyll output)."""
import argparse,json,re
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
root=parser.parse_args().root
inc=root/"_includes/research"
def variant_include(name,variant):
    return re.sub(r"{% if include.variant == 'ev' %}(.*?){% endif %}",lambda m:m.group(1) if variant=="ev" else "",(inc/name).read_text(),flags=re.S)
data=json.loads((root/"_data/research_content.json").read_text())
layouts=json.loads((root/"_data/research_layouts.json").read_text())
payload={"data":data,"layouts":layouts,"variants":{},"layoutStyle":re.search(r"<style>.*?</style>",(inc/"layout-render.html").read_text(),re.S)[0]}
for v in ("marketing","ev"):
    markup=(inc/f"{v}-body.html").read_text()
    labels=dict(re.findall(r'<a href="#([^"]+)">\{\{ include.copy.navigation.(\w+) \| escape \}\}</a>',markup))
    payload["variants"][v]={"markup":markup,"labels":labels,"style":variant_include("components-style.html",v),"script":variant_include("components-script.html",v),"baseCSS":(root/"assets/research-case.css").read_text()}
encoded=json.dumps(payload,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
template=(root/"scripts/research-studio-template.html").read_text()
(root/"scripts/research-studio.html").write_text(template.replace("__PAYLOAD__",encoded))
print("Built scripts/research-studio.html")
