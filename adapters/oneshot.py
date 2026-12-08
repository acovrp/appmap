#!/usr/bin/env python3
# appmap one-shot: every app gets a record with explicit provenance + confidence.
#   1. AppFunctions (typed lane)      <- OS registry
#   2. manifest deep links + main     <- registry.json
#   3. code vocabulary:
#        JS apps   -> Hermes string table (HBCReader, ~2.5s)
#        native    -> DEX string scan (hosts, paths, schemes, ~1s)
#   4. quality gate: status ok | thin(+reason)  (nothing is silently empty)
import json, os, re, socket, subprocess, sys, tempfile, time, zipfile

TOK = open("/sdcard/Download/.appmap_token").read().strip()
OUT = "/sdcard/Download/codes1"          # one-shot output dir
APKS = "/sdcard/Download/apks"
REG = "/sdcard/Download/appmap-sdk/map/index.json"
MAGIC = bytes.fromhex("c61fbc03c103191f")

API = re.compile(r"(?i)^(?:(?:api|v[0-9]+|rest)/)?(?:cart|order|orders|product|products|user|users|account|accounts|search|category|categories|payment|payments|wallet|profile|address|offer|offers|store|stores|inventory|bnpl|banner|listing|listings|wishlist|pdp|graphql|mutation|query|checkout|subscription|subscriptions|reward|rewards|ticket|tickets|booking|bookings|ride|rides|trip|trips|hotel|hotels|flight|flights|bill|bills|recharge|transfer|statement|kyc|loan|loans|claim|claims|policy|policies|renewal|renewals)/[a-z0-9/{}_\-.?=&]{2,70}$")
ROUTE = re.compile(r"^/[a-z][a-z0-9_/\-{}]{2,44}$")
SCHEME = re.compile(r"^([a-z][a-z0-9+.\-]{2,16})://")
HOST = re.compile(r"^https?://([a-z0-9.\-]+\.[a-z]{2,})", re.I)
LABEL = re.compile(r"^[A-Z][A-Za-z0-9 &'\-]{3,30}$")
STOP = {"ANDROID", "REACT", "JAVASCRIPT", "HTTP", "JSON", "UTF", "API", "ERROR", "NULL", "TRUE", "FALSE"}

def ex(cmd, timeout=180):
    s = socket.create_connection(("127.0.0.1", 8797), timeout=15)
    s.sendall((TOK + "\n" + cmd + "\n").encode()); s.shutdown(socket.SHUT_WR)
    b = b""
    s.settimeout(timeout)
    while True:
        c = s.recv(65536)
        if not c: break
        b += c
    s.close()
    return b.decode(errors="replace")

def hbc_strings(path):
    from hermes_dec.parsers.hbc_file_parser import HBCReader
    r = HBCReader()
    with open(path, "rb") as f:
        r.read_whole_file(f)
    return [s for s in r.strings if isinstance(s, str)]

def dex_strings(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if not re.match(r"classes\d*\.dex$", n):
                continue
            b = z.read(n)
            for m in re.finditer(rb"[ -~]{4,90}", b):
                out.append(m.group().decode(errors="ignore"))
    return out

def classify(strings):
    api, routes, schemes, hosts, labels = set(), set(), set(), set(), set()
    for s in strings:
        if API.match(s): api.add(s)
        elif ROUTE.match(s): routes.add(s)
        m = SCHEME.match(s)
        if m: schemes.add(m.group(1))
        m = HOST.match(s)
        if m: hosts.add(m.group(1).lower())
        if LABEL.match(s) and s.split()[0] not in STOP: labels.add(s)
    return (sorted(api)[:150], sorted(routes)[:80], sorted(schemes)[:20],
            sorted(hosts)[:25], sorted(labels)[:150])

def one(pkg, reg):
    t0 = time.time()
    apk = os.path.join(APKS, pkg + ".apk")
    rec = {"package": pkg, "brand": reg.get(pkg, {}).get("brand", pkg),
           "category": reg.get(pkg, {}).get("category", "other"),
           "tier": reg.get(pkg, {}).get("tier", "ui"),
           "deeplinks": reg.get(pkg, {}).get("schemes", []),
           "sources": [], "status": "thin", "reason": ""}
    if "COPIED" not in ex("p=$(pm path %s 2>/dev/null | head -1 | sed 's/package://'); [ -n \"$p\" ] && cp \"$p\" %s && echo COPIED" % (pkg, apk)):
        rec["reason"] = "apk not readable"; return rec
    strings, kind = [], "none"
    try:
        with zipfile.ZipFile(apk) as z:
            bundles = []
            for n in z.namelist():
                if not n.startswith("assets/") and not n.endswith((".bundle", ".hbc")):
                    continue
                info = z.getinfo(n)
                if info.file_size < 4096: continue
                try:
                    if z.read(n)[:8] == MAGIC: bundles.append((n, info.file_size))
                except Exception: pass
            if bundles:
                n, _ = max(bundles, key=lambda x: x[1])
                tmp = tempfile.mktemp(suffix=".bundle")
                with open(tmp, "wb") as f: f.write(z.read(n))
                strings = hbc_strings(tmp); kind = "hermes:" + n
                os.remove(tmp)
    except Exception as e:
        rec["reason"] = "bundle error %s" % str(e)[:40]
    if not strings:
        try:
            strings = dex_strings(apk); kind = "dex"
        except Exception as e:
            rec["reason"] = "dex error %s" % str(e)[:40]
    try: os.remove(apk)
    except OSError: pass
    api, routes, schemes, hosts, labels = classify(strings)
    rec.update({"code_source": kind, "string_count": len(strings),
                "api_actions": api, "routes": routes, "schemes": schemes,
                "api_hosts": hosts, "labels": labels,
                "ms": int((time.time() - t0) * 1000)})
    # quality gate
    if rec["tier"] == "typed":
        rec.update(status="ok", reason="AppFunctions"); rec["sources"].append("appfunctions")
    if api or routes:
        rec.setdefault("sources", []).append("code-vocabulary")
    if rec["deeplinks"]:
        rec["sources"].append("deeplinks")
    if rec["status"] != "ok":
        if len(api) + len(routes) >= 5:
            rec["status"] = "ok"
        elif len(api) + len(routes) > 0:
            rec.update(status="thin", reason="only %d routes" % (len(api) + len(routes)))
        else:
            rec.update(status="thin", reason="no vocabulary (%s, %d strings)" % (kind, len(strings)))
    return rec

def main():
    os.makedirs(OUT, exist_ok=True); os.makedirs(APKS, exist_ok=True)
    idx = json.load(open(REG))
    reg = {a["package"]: a for a in idx["apps"]}
    pkgs = sorted(reg)
    done = {f[:-len(".code.json")] for f in os.listdir(OUT) if f.endswith(".code.json")}
    todo = [p for p in pkgs if p not in done]
    print("apps=%d done=%d todo=%d" % (len(pkgs), len(done), len(todo)), flush=True)
    for i, pkg in enumerate(todo, 1):
        rec = one(pkg, reg)
        json.dump(rec, open(os.path.join(OUT, pkg + ".code.json"), "w"), indent=1)
        print("%3d/%d %-42s %-5s api=%-3d routes=%-3d src=%s %dms" % (
            i, len(todo), pkg[:42], rec["status"], len(rec.get("api_actions") or []),
            len(rec.get("routes") or []), rec.get("code_source", "?")[:12], rec.get("ms", 0)), flush=True)
    print("SWEEP_DONE", flush=True)

if __name__ == "__main__":
    main()
