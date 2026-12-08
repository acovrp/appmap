#!/usr/bin/env python3
import json, time
D="/sdcard/Download/appmap-sdk"
typed=[l.strip() for l in open(D+"/typed.txt") if l.strip()]
seen=set(); apps=[]
def hint_for(pkg, schemes):
    if not schemes: return ""
    low=pkg.lower()
    for s in schemes:
        if s.lower() in low: return s+"://"
    cand=[s for s in schemes if s.islower() and s.isalpha() and len(s)<=14]
    return (cand[0] if cand else sorted(schemes, key=len)[0])+"://"
for line in open(D+"/apps.tsv", errors="replace"):
    if line.startswith("DONE"): continue
    p=line.rstrip("\n").split("\t")
    if len(p)<3: continue
    pkg, main, sch = p[0], p[1].strip(), p[2].strip()
    schemes=[s for s in sch.split(",") if s]
    if not main or main.endswith("/.") or main=="No activity found": main=""
    t="typed" if pkg in typed else ("intent" if schemes else "ui")
    seen.add(pkg)
    apps.append({"package":pkg,"main":main,"schemes":schemes[:10],"tier":t,
                 "lane":"appmap_call" if t=="typed" else ("appmap_open" if schemes else "appmap_screen"),
                 **({"hint":hint_for(pkg,schemes)} if schemes else {})})
for pkg in typed:
    if pkg in seen: continue
    apps.append({"package":pkg,"main":"","schemes":[],"tier":"typed","lane":"appmap_call","system":True})
apps.sort(key=lambda a:({"typed":0,"intent":1,"ui":2}[a["tier"]], a["package"]))
out={"generated":time.strftime("%Y-%m-%dT%H:%M:%S"),"count":len(apps),
     "tiers":{t:sum(1 for a in apps if a["tier"]==t) for t in ("typed","intent","ui")},"apps":apps}
json.dump(out, open(D+"/registry.json","w"), indent=1)
print("apps=%d typed=%d intent=%d ui=%d" % (len(apps), out["tiers"]["typed"], out["tiers"]["intent"], out["tiers"]["ui"]))
for a in apps[:3]+[x for x in apps if x["package"]=="com.zeptoconsumerapp"]:
    print(" ", a["tier"], a["package"], a.get("hint",""))
