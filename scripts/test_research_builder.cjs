/* Exercise the real builder data and composer without a browser. Run after generator. */
const fs=require("node:fs"), path=require("node:path"), vm=require("node:vm"), assert=require("node:assert/strict");
const root=process.argv[2]||path.resolve(__dirname,"..");
const file=fs.readFileSync(path.join(root,"scripts/research-studio.html"),"utf8");
const data=file.match(/<script id="studio-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const code=file.match(/<script>([\s\S]*?)<\/script>/)[1].replace(/refresh\(\);\s*$/,"");
const nodes=new Map();
function element(id){if(!nodes.has(id))nodes.set(id,{value:id==="variant"?"marketing":"",textContent:id==="studio-data"?data:""});return nodes.get(id);}
const context={document:{getElementById:element},console,assert,JSON,Object,Set,confirm:()=>true};
vm.runInNewContext(code+`
;for(const v of ["marketing","ev"]){
 const original=compose(v);
 assert.equal((original.match(/class="rc-panel(?: design-section)?"/g)||[]).length>=5,true);
 assert.ok(!original.includes("{{ include.copy"));
 assert.ok(!original.includes("<!--research-panel:"));
 const order=layouts[v].sections.map(x=>x.id);
 const cfg=layouts[v];const removed=cfg.sections.shift();cfg.sections.reverse();cfg.animation="once";
 cfg.sections.push({kind:"callout",id:"custom-1",design:"accent",title:"Test <heading>",text:"Text & evidence",heading_a:"",heading_b:"",text_b:""});
 const modified=compose(v);assert.ok(!modified.includes('href="#'+removed.id+'"'));assert.ok(!modified.includes('id="'+removed.id+'"'));
 assert.ok(modified.includes('data-research-design="accent"'));
 assert.ok(modified.includes('data-research-animation="once"'));
 assert.ok(modified.includes("Test &lt;heading&gt;"));assert.ok(modified.includes("Text &amp; evidence"));
 const orderNow=cfg.sections.map(x=>x.id);
 assert.deepEqual(orderNow.map(id=>modified.indexOf('href="#'+id+'"')),orderNow.map(id=>modified.indexOf('href="#'+id+'"')).slice().sort((a,b)=>a-b));
 assert.ok(validLayouts(layouts));
 cfg.sections.push({...cfg.sections[0]});assert.equal(validLayouts(layouts),false);cfg.sections.pop();
 layouts[v]=defaults(v);assert.ok(validLayouts(layouts));
}
console.log("PASS: render both, reordering, removal, extra sections, escaped text, motion options, duplicate rejection.");
`,context);
