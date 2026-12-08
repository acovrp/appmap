#!/usr/bin/env python3
# appmap code-reader FAST - 2s per app (85x faster than full disassembly).
# Uses hermes_dec's HBCReader, which parses the header + string tables directly and
# never disassembles instructions. Requires: pip install hermes-dec
# usage: python3 code_reader_fast.py <apk> <package> <out.json>
import json, os, re, sys, time, zipfile
from hermes_dec.parsers.hbc_file_parser import HBCReader

API = re.compile(r"^(?:(?:api|v[0-9]+)/)?(?:cart|order|orders|product|products|user|users|account|search|category|categories|payment|payments|wallet|profile|address|offer|store|stores|inventory|bnpl|banner|listing|wishlist|pdp)/[a-z0-9/{}_-]{2,60}$")
ROUTE = re.compile(r"^/[a-z][a-z0-9_/{}-]{2,40}$")
SCHEME = re.compile(r"^([a-z][a-z0-9+.-]{2,14})://")
LABEL = re.compile(r"^[A-Z][A-Za-z0-9 ]{3,28}$")

def strings_of(bundle):
    r = HBCReader()
    with open(bundle, "rb") as f:
        r.read_whole_file(f)
    return [s for s in r.strings if isinstance(s, str)]

def main(apk, pkg, out):
    t0 = time.time()
    z = zipfile.ZipFile(apk)
    MAGIC = bytes.fromhex("c61fbc03c103191f")
    c = []
    for n in z.namelist():
        info = z.getinfo(n)
        if info.file_size < 4096 or not n.startswith("assets/") and not n.endswith((".bundle", ".hbc")):
            continue
        try:
            if z.read(n)[:8] != MAGIC:
                continue
        except Exception:
            continue
        c.append((n, info.file_size))
    if not c:
        json.dump({"schema": "appmap-code/1", "package": pkg, "framework": "native", "ms": 0},
                  open(out, "w"), indent=1)
        print("%s native -> %s" % (pkg, out)); return
    name, _ = max(c, key=lambda x: x[1])
    data = z.read(name)
    import tempfile
    tmp = tempfile.mktemp(suffix=".bundle")
    with open(tmp, "wb") as f:
        f.write(data)
    try:
        strs = strings_of(tmp)
    finally:
        try: os.remove(tmp)
        except OSError: pass
    doc = {"schema": "appmap-code/1", "package": pkg, "framework": "js-bundle",
           "bundle": name, "string_count": len(strs),
           "api_actions": sorted({s for s in strs if API.match(s)})[:120],
           "routes": sorted({s for s in strs if ROUTE.match(s)})[:60],
           "schemes": sorted({m.group(1) for s in strs for m in [SCHEME.match(s)] if m}),
           "label_candidates": sorted({s for s in strs if LABEL.match(s)})[:120],
           "ms": int((time.time() - t0) * 1000)}
    json.dump(doc, open(out, "w"), indent=1)
    print("%-38s strings=%-6d api=%-3d routes=%-3d %dms" % (
        pkg, len(strs), len(doc["api_actions"]), len(doc["routes"]), doc["ms"]))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
