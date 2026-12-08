#!/usr/bin/env python3
# appmap batch code-reader - parallel, stream-only (never writes the huge .hasm)
# usage: python3 wave.py <apk_dir_or_list.txt> <out_dir> [workers]
import json, os, re, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor

DIS = os.path.expanduser("~/hermes-dec/hbc-disassembler")
API = re.compile(r"^(?:v[0-9]+/)?(?:cart|order|product|user|account|search|category|payment|wallet|profile|address|offer|store)/[a-z0-9/{}_-]{2,60}$")
ROUTE = re.compile(r"^/[a-z][a-z0-9_/{}-]{2,40}$")
SCHEME = re.compile(r"^([a-z][a-z0-9+.-]{2,14})://")
LABEL = re.compile(r"^[A-Z][A-Za-z0-9 ]{3,28}$")

def one(apk, outdir):
    pkg = os.path.basename(apk)[:-4]
    try:
        z = zipfile.ZipFile(apk)
        c = [(n, z.getinfo(n).file_size) for n in z.namelist() if n.endswith((".bundle", ".hbc"))]
        if not c:
            json.dump({"package": pkg, "framework": "native"}, open(os.path.join(outdir, pkg + ".code.json"), "w"))
            return pkg, 0, 0
        name, _ = max(c, key=lambda x: x[1])
        wd = tempfile.mkdtemp()
        path = z.extract(name, wd)
        r = subprocess.run(["python3", DIS, path, "/dev/stdout"], capture_output=True, text=True)
        strs = sorted(set(re.findall(r"# String: '(.*?)'", r.stdout)))
        os.system("rm -rf %s" % wd)
        doc = {"schema": "appmap-code/1", "package": pkg, "framework": "js-bundle",
               "string_count": len(strs),
               "api_actions": [s for s in strs if API.match(s)][:80],
               "routes": [s for s in strs if ROUTE.match(s)][:60],
               "schemes": sorted({m.group(1) for s in strs for m in [SCHEME.match(s)] if m}),
               "label_candidates": [s for s in strs if LABEL.match(s)][:120]}
        json.dump(doc, open(os.path.join(outdir, pkg + ".code.json"), "w"), indent=1)
        return pkg, len(strs), len(doc["api_actions"])
    except Exception as e:
        return pkg, -1, str(e)[:60]

def main(src, outdir, workers=6):
    os.makedirs(outdir, exist_ok=True)
    if os.path.isdir(src):
        apks = [os.path.join(src, f) for f in os.listdir(src) if f.endswith(".apk")]
    else:
        apks = [l.strip() for l in open(src) if l.strip()]
    print("apps:", len(apks), "workers:", workers, flush=True)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for pkg, n, a in ex.map(lambda a: one(a, outdir), apks):
            print("%-40s strings=%s api=%s" % (pkg, n, a), flush=True)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6)
