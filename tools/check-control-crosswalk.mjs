#!/usr/bin/env node
// SPDX-License-Identifier: Apache-2.0
// Documentation-only structural checker. No runtime product dependency.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { resolve, dirname } from "node:path";

function audit(docs) {
  const errors=[],require=(ok,msg)=>{if(!ok)errors.push(msg)},unique=(xs,label)=>{require(new Set(xs).size===xs.length,"Duplicate "+label);return new Set(xs)},families=new Set(),framework=new Map(),counts={};
  const get=name=>{const body=docs["docs/"+name+".md"];if(typeof body!=="string")throw Error("Missing "+name);return body};
  const ids=/PM-V(?:PCI|SOC|ISO)-[A-Z0-9-]+/g;
  for(const [name,code,expected,indexCount] of [["PCI_DSS_IMPLEMENTATION_MATRIX","PCI",280,250],["SOC2_IMPLEMENTATION_MATRIX","SOC",61,61],["ISO27001_IMPLEMENTATION_MATRIX","ISO",123,93]]){
    const content=get(name),lines=content.split("\n"),detail=new Map(),index=new Map();
    for(const line of lines){
      if(!line.startsWith("| "))continue;
      const cells=line.slice(2,-2).split(" | ");
      const first=cells[0].split(" / ")[0];
      const matches=[...line.matchAll(new RegExp("PM-V"+code+"-([A-Z0-9-]+):","g"))];
      if(matches.length){
        require(matches.length===1,"Multiple verification identifiers in "+first);
        const id="PM-V"+code+"-"+matches[0][1],converted=matches[0][1].replaceAll("-",".");
        require(first===converted,"Requirement/verification identifier mismatch: "+first+" "+id);
        require(!framework.has(id),"Duplicate framework row "+id);
        const parents=new Set((cells[1].match(/PM-C\d{2}-01/g)||[]).map(x=>x.slice(0,6)));
        require(parents.size>0,"No parent control: "+id);
        framework.set(id,parents);detail.set(first,parents);
      }else{
        const isIndex=code==="PCI"?/^\d+(?:\.\d+){2,}$/.test(first):code==="SOC"?/^(?:CC|A|PI|C|P)\d+\.\d+$/.test(first):/^A\.\d+\.\d+$/.test(first);
        if(isIndex&&/^PM-C\d{2}(?:, PM-C\d{2})*$/.test(cells[1]||"")){
          require(!index.has(first),"Duplicate index row "+first);index.set(first,new Set(cells[1].split(", ")));
        }
      }
    }
    require(detail.size===expected,name+" expected "+expected+" draft rows, got "+detail.size);
    require(index.size===indexCount,name+" expected "+indexCount+" index rows, got "+index.size);
    for(const [key,parents] of index){const found=detail.get(key);require(found&&[...found].sort().join() === [...parents].sort().join(),"Index/detail mismatch "+code+" "+key);}
    counts[code]=detail.size;
  }
  const design=get("CONTROL_IMPLEMENTATION_DESIGN"),parents=[],subs=[],verification=[],links=[];
  for(const line of design.split("\n")){
    let m=line.match(/^\| (PM-C\d{2}-01) \|/);
    if(m){parents.push(m[1]);families.add(m[1].slice(0,6));}
    else if((m=line.match(/^\| (PM-C\d{2}-\d{2}) — /)))subs.push(m[1]);
    else if((m=line.match(/^\| (PM-C\d{2}-\d{2}) \| (PM-V.*) \|$/)))for(const id of m[2].match(ids)||[])links.push([m[1],id]);
    else continue;
    if(!line.includes(" — ")&&!/^.+?PM-V\d{2}-\d{2}:/.test(line))continue;
    const test=line.match(/PM-V(\d{2}-\d{2}):/);
    require(test&&m[1]==="PM-C"+test[1],"Control/test mismatch "+m[1]);if(test)verification.push(test[1]);
  }
  const parentSet=unique(parents,"parent control"),subSet=unique(subs,"subcontrol");
  require(parentSet.size===17,"Expected 17 control families");
  require(unique(verification,"shared verification ID").size===parentSet.size+subSet.size,"Control/verification count mismatch");
  for(const [id,fs] of framework)for(const f of fs)require(parentSet.has(f+"-01"),"Unknown parent "+f+" for "+id);
  for(const s of subSet)require(parentSet.has(s.slice(0,6)+"-01"),"Unknown parent for "+s);
  const linkSet=unique(links.map(x=>x.join(" ")),"narrower link");
  const mappedPairs=new Set(),mappedRows=new Set(),mappedSubs=new Set();
  for(const [sub,id] of links){const parent=sub.slice(0,6);require(subSet.has(sub),"Unknown subcontrol "+sub);require(framework.get(id)?.has(parent),"Missing or incompatible framework parent "+sub+" "+id);mappedPairs.add(parent+" "+id);mappedRows.add(id);mappedSubs.add(sub);}
  for(const sub of subSet)require(mappedSubs.has(sub),"Subcontrol without crosswalk "+sub);
  const missing=[];for(const [id,fs] of framework)for(const f of fs)if(!mappedPairs.has(f+" "+id))missing.push(f+" "+id);
  const unlinked=[...framework.keys()].filter(id=>!mappedRows.has(id));const parentLinks=[...framework.values()].reduce((n,fs)=>n+fs.size,0);
  require(framework.size===464,"Unexpected framework inventory count");require(unlinked.length===0,"Framework row(s) without narrower link: "+unlinked.length);
  const extra={};
  for(const [name,re,n,label] of [["RULES_ENGINE",/^\| (PM-VRULE-\d+) \|/gm,16,"rules"],["PLATFORM_ENGINEERING",/^\| (PM-VTOP-\d+) \|/gm,12,"topology"],["TRACEABILITY",/^\| (PM-R\d+) \|/gm,28,"requirements"],["REMEDIATION_BLOCKERS",/^\| (BL-\d+) \|/gm,9,"blockers"]]){
    extra[label]=unique([...get(name).matchAll(re)].map(x=>x[1]),label).size;require(extra[label]===n,"Unexpected "+label+" count");
  }
  return {errors,counts,frameworkRows:framework.size,parents:parentSet.size,subcontrols:subSet.size,links:linkSet.size,parentPairs:parentLinks,mappedPairs:mappedPairs.size,gaps:missing.length,unlinked,missing,...extra};
}

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const names = ["PCI_DSS_IMPLEMENTATION_MATRIX","SOC2_IMPLEMENTATION_MATRIX","ISO27001_IMPLEMENTATION_MATRIX","CONTROL_IMPLEMENTATION_DESIGN","RULES_ENGINE","PLATFORM_ENGINEERING","TRACEABILITY","REMEDIATION_BLOCKERS"];
const docs = Object.fromEntries(names.map(name => {
  const path = "docs/" + name + ".md";
  return [path, readFileSync(resolve(root, path), "utf8")];
}));
const result = audit(docs);
console.log(JSON.stringify(result, null, 2));
// Known parent-pair gaps remain visible, not silently treated as passes.
// Strict mode is for the eventual complete draft crosswalk, not product acceptance.
if (result.errors.length || (process.argv.includes("--require-complete") && result.gaps)) process.exitCode = 1;
