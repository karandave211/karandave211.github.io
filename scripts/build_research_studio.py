#!/usr/bin/env python3
"""Build an offline, read-only-by-default research preview and JSON editor.
Run from any directory: python3 scripts/build_research_studio.py
The generated file is deliberately excluded from the public Jekyll site.
"""
import argparse
import json
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
args = parser.parse_args()
root = args.root
includes = root / "_includes/research"
data = json.loads((root / "_data/research_content.json").read_text())
styles = (root / "assets/research-case.css").read_text()
def variant_include(name, variant):
    return re.sub(r"{% if include.variant == 'ev' %}(.*?){% endif %}",
                  lambda m: m.group(1) if variant == "ev" else "",
                  (includes / name).read_text(), flags=re.S)
payload = {"data": data, "variants": {}}
for variant in ("marketing", "ev"):
    payload["variants"][variant] = {
        "markup": (includes / f"{variant}-body.html").read_text(),
        "style": variant_include("components-style.html", variant),
        "script": variant_include("components-script.html", variant),
        "baseCSS": styles,
    }
encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
document = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Insights Studio — Research components</title>
<style>
:root{--ink:#203831;--muted:#65736c;--paper:#fff;--bg:#f2f4ef;--line:#d7ded6;--accent:#456b51}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.45 Arial,sans-serif}
header{background:#243c32;color:#f8fbf7;padding:17px clamp(16px,3vw,42px);display:flex;align-items:center;justify-content:space-between;gap:15px;flex-wrap:wrap}
h1,h2,p{margin:0}h1{font:400 25px Georgia,serif}header small{color:#d0dfd5}main{max-width:1600px;margin:auto;padding:23px clamp(12px,2.5vw,34px)}
.toolbar{display:flex;justify-content:space-between;align-items:end;gap:14px;flex-wrap:wrap;margin-bottom:18px}
.controlset{display:flex;align-items:end;gap:12px;flex-wrap:wrap}label{display:block;color:var(--muted);font-size:12px;font-weight:600;letter-spacing:.01em;margin-bottom:4px}
select,button,input,textarea{font:inherit;color:inherit}select,input,textarea{border:1px solid var(--line);border-radius:6px;background:white;padding:8px}
button,.file-button{border:1px solid var(--line);border-radius:6px;background:white;padding:9px 12px;cursor:pointer;color:var(--ink);font-weight:600;display:inline-flex;align-items:center}
button.primary{background:var(--accent);border-color:var(--accent);color:#fff}button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:white}
button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible,.file-button:focus-within{outline:3px solid #bd8c39;outline-offset:2px}
.layout{display:grid;grid-template-columns:minmax(275px,340px) minmax(0,1fr);gap:17px;align-items:start}
.panel{background:var(--paper);border:1px solid var(--line);border-radius:9px;overflow:hidden}
.panel-head{padding:16px;border-bottom:1px solid var(--line)}h2{font:400 21px Georgia,serif}.sub{font-size:12px;color:var(--muted);margin-top:6px}
.fields{padding:12px 15px;max-height:70vh;overflow:auto}.field{margin:0 0 14px}.field textarea{display:block;width:100%;min-height:64px;resize:vertical;line-height:1.55}.field textarea:focus{border-color:var(--accent)}
.field label{text-transform:capitalize}.preview-head{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:13px 16px;border-bottom:1px solid var(--line)}
.preview-stage{background:#e8ece7;padding:14px;min-height:540px;display:flex;justify-content:center}
iframe{border:1px solid #c4cfc4;display:block;background:white;width:100%;height:74vh;min-height:500px;max-width:100%;border-radius:5px}
iframe.mobile{width:390px}.status{font-size:12px;color:#d0dfd5}#notice{min-height:18px;margin:8px 0;color:var(--accent);font-size:12px}.file-button input{position:absolute;opacity:0;width:1px;height:1px}
.help{padding:12px 15px;border-top:1px solid var(--line);font-size:12px;color:var(--muted)}.help a{color:var(--accent)}
@media(max-width:800px){.layout{grid-template-columns:1fr}.fields{max-height:42vh}.preview-stage{padding:6px}iframe{height:65vh}.toolbar{align-items:start}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
</style></head><body>
<header><div><h1>Insights Studio</h1><small>Research component showcase and content editor</small></div><span class="status" id="status">Local editing · no automatic publishing</span></header>
<main>
<div class="toolbar">
<div class="controlset"><div><label for="variant">Research template</label><select id="variant"><option value="marketing">AI in marketing</option><option value="ev">Electric two-wheeler research</option></select></div>
<div><label for="section">Component / section</label><select id="section"></select></div></div>
<div class="controlset"><label class="file-button" for="import">Import JSON<input type="file" accept=".json,application/json" id="import"></label><button id="reset">Reset section</button><button class="primary" id="export">Export edited JSON</button></div>
</div><div id="notice" role="status" aria-live="polite"></div>
<div class="layout">
<section class="panel"><div class="panel-head"><h2>Edit content</h2><p class="sub">Copy is separate from layout. Edits appear in the preview; nothing is uploaded.</p></div><div class="fields" id="fields"></div><div class="help">Export the JSON and submit it as a change to <code>_data/research_content.json</code> on a review branch. <a href="https://github.com/karandave211/karandave211.github.io" target="_blank" rel="noopener">Open repository</a>.</div></section>
<section class="panel"><div class="preview-head"><div><h2>Live component preview</h2><p class="sub">Uses the approved research templates and interaction scripts.</p></div><div><button id="desktop" aria-pressed="true">Desktop</button> <button id="mobile" aria-pressed="false">Mobile</button></div></div><div class="preview-stage"><iframe id="preview" title="Research component preview" sandbox="allow-scripts"></iframe></div></section>
</div>
</main>
<script id="studio-data" type="application/json">__PAYLOAD__</script>
<script>
"use strict";
const model=JSON.parse(document.getElementById('studio-data').textContent);
const clone=x=>JSON.parse(JSON.stringify(x));
let draft=clone(model.data), pending, dirty=false;
const $=id=>document.getElementById(id);
const names={page:"Page navigation",hero:"Research introduction",overview:"Research overview",navigation:"Table of contents",context:"Research context",methodology:"Methodology",findings:"Comparison and strategy map",segments:"Consumer segments",competition:"Brand explorer",implications:"Marketing playbook",limitations:"Evidence boundaries",sources:"Academic citations",related_research:"Related research"};
const selectorFor={page:".rc-back",hero:".rc-hero",overview:".overview",navigation:".rc-toc",context:"#context",methodology:"#methodology",findings:"#findings",segments:"#segments",competition:"#competition",implications:"#implications",limitations:"#limitations",sources:"#sources",related_research:"#related-research"};
function html(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function notice(msg){$("notice").textContent=msg;}
function changed(){dirty=true;$("status").textContent="Unsaved local edits · export to retain";}
function selection(){return [ $("variant").value, $("section").value ];}
function options(prefer){let v=$("variant").value;$("section").replaceChildren();Object.keys(draft[v]).forEach(k=>{const o=document.createElement("option");o.value=k;o.textContent=names[k]||k;$("section").append(o);});$("section").value=Object.hasOwn(draft[v],prefer)?prefer:"findings";}
function fields(){const [v,s]=selection(), container=$("fields");container.replaceChildren();Object.entries(draft[v][s]).forEach(([key,value],i)=>{const wrap=document.createElement("div");wrap.className="field";const lab=document.createElement("label"), input=document.createElement("textarea");input.id="field-"+i;lab.htmlFor=input.id;lab.textContent=key.replaceAll("_"," ");input.value=value;input.rows=value.length>140?5:2;input.addEventListener("input",()=>{draft[v][s][key]=input.value;changed();clearTimeout(pending);pending=setTimeout(render,230);});wrap.append(lab,input);container.append(wrap);});container.scrollTop=0;}
function render(){const [v,s]=selection(), variant=model.variants[v];
  const body=variant.markup.replace(/\{\{ include\.copy\.(\w+)\.(\w+) \| escape \}\}/g,(_,sec,key)=>html(draft[v][sec][key])).replace(/src="\/assets\//g,'src="https://karandave211.github.io/assets/');
  const target=JSON.stringify(selectorFor[s]||".research-case");
  const scrollScript='<script>document.addEventListener("click",e=>{if(e.target.closest("a"))e.preventDefault();});window.addEventListener("load",()=>{const el=document.querySelector('+target+');if(el)el.scrollIntoView({block:"start",behavior:"instant"});});<\/script>';
  $("preview").srcdoc='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; script-src \'unsafe-inline\'; img-src https://karandave211.github.io data:;"><style>body{margin:0;font-family:Arial,sans-serif}*{box-sizing:border-box}'+variant.baseCSS+'</style>'+variant.style+'</head><body>'+body+variant.script+scrollScript+'</body></html>';
}
function refresh(){fields();render();}
$("variant").addEventListener("change",()=>{options($("section").value);refresh();});
$("section").addEventListener("change",refresh);
$("desktop").onclick=()=>{ $("preview").classList.remove("mobile");$("desktop").setAttribute("aria-pressed","true");$("mobile").setAttribute("aria-pressed","false");render(); };
$("mobile").onclick=()=>{ $("preview").classList.add("mobile");$("desktop").setAttribute("aria-pressed","false");$("mobile").setAttribute("aria-pressed","true");render(); };
$("reset").onclick=()=>{const [v,s]=selection();if(!confirm("Reset this section to the bundled version?"))return;draft[v][s]=clone(model.data[v][s]);changed();refresh();notice("Section reset.");};
function validShape(newData,base){if(!newData||typeof newData!=="object"||Array.isArray(newData))return false;const k=Object.keys(base);return Object.keys(newData).length===k.length&&k.every(key=>Object.hasOwn(newData,key)&&(typeof base[key]==="string"?typeof newData[key]==="string":validShape(newData[key],base[key])));}
$("import").addEventListener("change",async e=>{const file=e.target.files[0];if(!file)return;try{if(file.size>2*1024*1024)throw Error("File is too large.");const next=JSON.parse(await file.text());if(!validShape(next,model.data))throw Error("JSON fields do not match this template version.");if(dirty&&!confirm("Replace current local edits with imported content?"))return;draft=next;changed();refresh();notice("JSON imported. Review changes before exporting.");}catch(err){notice(err.message);}finally{e.target.value="";}});
$("export").onclick=()=>{const blob=new Blob([JSON.stringify(draft,null,2)+"\n"],{type:"application/json"}),url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="research_content.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);dirty=false;$("status").textContent="JSON exported · not published";notice("Download exported. Submit through GitHub after review.");};
options("findings");refresh();
</script></body></html>'''
(root / "scripts/research-studio.html").write_text(document.replace("__PAYLOAD__", encoded))
print("Built scripts/research-studio.html")
