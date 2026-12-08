#!/usr/bin/env python3
# appmap code-reader v2 - the working static pipeline.
# Why v1 failed: regex over a Hermes bundle only sees byte noise; hbctool fails on new HBC.
# hermes-dec (P1sec) disassembles correctly and every instruction carries "# String: '<value>'".
# Pipeline: APK -> assets/*.bundle -> hbc-disassembler -> string table -> capability map
# usage: python3 code_reader.py <apk> <package> <out.json>
import json, os, re, subprocess, sys, tempfile, zipfile

HBC_DIS = os.path.expanduser("~/hermes-dec/hbc-disassembler")

def strings_from_bundle(bundle, workdir):
    hasm = os.path.join(workdir, "app.hasm")
    r = subprocess.run(["python3", HBC_DIS, bundle, hasm], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(hasm):
        return []
    rx = re.compile(r"# String: '(.*?)'")
    seen, out = set(), []
    with open(hasm, errors="ignore") as f:
        for line in f:
            m = rx.search(line)
            if m:
                s = m.group(1)
                if s not in seen:
                    seen.add(s); out.append(s)
    try: os.remove(hasm)
    except OSError: pass
    return out

def classify(strings):
    route_rx = re.compile(r"^/[a-z][a-z0-9_/{}-]{2,40}$")
    api_rx = re.compile(r"^(v[0-9]+/)?(cart|order|product|user|account|search|category|payment|wallet|profile|address|offer|store|inventory)/[a-z0-9/{}_-]{2,60}$")
    scheme_rx = re.compile(r"^([a-z][a-z0-9+.-]{2,14})://")
    label_rx = re.compile(r"^[A-Z][A-Za-z0-9 ]{3,28}$")
    stop = ("ANDROID", "REACT", "JAVASCRIPT", "HTTP", "JSON", "UTF", "API", "ERROR", "NULL")
    return {
        "routes": sorted({s for s in strings if route_rx.match(s)})[:60],
        "api_actions": sorted({s for s in strings if api_rx.match(s)})[:80],
        "schemes": sorted({m.group(1) for s in strings for m in [scheme_rx.match(s)] if m}),
        "label_candidates": sorted({s for s in strings if label_rx.match(s) and s.split()[0] not in stop})[:120],
    }

def main(apk, pkg, out):
    z = zipfile.ZipFile(apk)
    cands = [(n, z.getinfo(n).file_size) for n in z.namelist() if n.endswith((".bundle", ".hbc"))]
    if not cands:
        json.dump({"schema": "appmap-code/1", "package": pkg, "framework": "native",
                   "note": "no JS bundle; use DEX/API inventory"}, open(out, "w"), indent=1)
        print(pkg, "native ->", out); return
    name, _ = max(cands, key=lambda x: x[1])
    wd = tempfile.mkdtemp()
    p = z.extract(name, wd)
    strings = strings_from_bundle(p, wd)
    ev = classify(strings)
    doc = {"schema": "appmap-code/1", "package": pkg, "framework": "js-bundle",
           "bundle": name, "string_count": len(strings),
           "note": "capability vocabulary read from the app's own code; calls still execute inside the app"}
    doc.update(ev)
    json.dump(doc, open(out, "w"), indent=1)
    print("%s: strings=%d routes=%d api=%d schemes=%d labels=%d -> %s" % (
        pkg, len(strings), len(ev["routes"]), len(ev["api_actions"]), len(ev["schemes"]),
        len(ev["label_candidates"]), out))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
