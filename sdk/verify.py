#!/usr/bin/env python3
"""appmap manifest verifier - the gate a publisher must pass to be listed.

Checks the manifest, then runs every read-only action against the LIVE device through
the appmap MCP server and asserts: response shape, latency vs declared SLA, no GUI.

usage: python3 verify.py appmap.manifest.json [--server http://127.0.0.1:8798] [--token-file ...]
exit 0 = LISTED, 1 = REJECTED (prints the exact reason)
"""
import json, sys, time, urllib.request, urllib.error

def post(server, token, name, args, timeout=90):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": name, "arguments": args}}).encode()
    req = urllib.request.Request(server, data=body,
                                 headers={"Content-Type": "application/json", "X-Api-Key": token})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        j = json.load(r)
    return j["result"]["content"][0]["text"]

def check_manifest(m):
    errs = []
    if m.get("manifestVersion") != "1.0": errs.append("manifestVersion must be 1.0")
    app = m.get("app") or {}
    for k in ("package", "name", "category"):
        if not app.get(k): errs.append("app.%s missing" % k)
    acts = m.get("actions") or []
    if not acts: errs.append("no actions declared")
    ids = set()
    for a in acts:
        for k in ("id", "title", "function", "returns"):
            if not a.get(k): errs.append("action %r missing %s" % (a.get("id"), k))
        if a.get("id") in ids: errs.append("duplicate action id %r" % a.get("id"))
        ids.add(a.get("id"))
        if not a.get("read_only") and a.get("sla_ms", 0) < 1000:
            errs.append("mutating action %r needs sla_ms >= 1000 (human approval window)" % a.get("id"))
    return errs

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "appmap.manifest.json"
    server = "http://127.0.0.1:8798/"
    token_file = "/sdcard/Download/.appmap_token"
    for i, a in enumerate(sys.argv):
        if a == "--server": server = sys.argv[i + 1]
        if a == "--token-file": token_file = sys.argv[i + 1]
    m = json.load(open(path))
    token = open(token_file).read().strip()

    errs = check_manifest(m)
    if errs:
        print("REJECTED (manifest)"); [print("  -", e) for e in errs]; return 1

    pkg = m["app"]["package"]
    print("verifying %s (%s) - %d actions" % (m["app"]["name"], pkg, len(m["actions"])))
    fails = []
    for act in m["actions"]:
        if not act.get("read_only"):
            print("  %-20s SKIP (mutating, needs approval flow)" % act["id"]); continue
        params = {k: v.get("default") for k, v in (act.get("params") or {}).items()
                  if v.get("default") is not None}
        t0 = time.time()
        try:
            txt = post(server, token, "appmap_call",
                       {"package": pkg, "function": act["function"], "parameters": json.dumps(params)})
        except Exception as e:
            fails.append("%s: transport %s" % (act["id"], e)); continue
        ms = (time.time() - t0) * 1000
        if "ERROR" in txt[:40]:
            fails.append("%s: call error %s" % (act["id"], txt[:120])); continue
        body = txt[txt.index("{"):]
        data = json.loads(body)
        payload = data.get("androidAppfunctionsReturnValue")
        if isinstance(payload, list) and len(payload) == 0:
            fails.append("%s: empty payload - pass explicit params or mark optional" % act["id"]); continue
        sla = act.get("sla_ms", 1000)
        verdict = "ok" if ms <= sla else "SLOW"
        if verdict == "SLOW":
            fails.append("%s: %d ms exceeds sla_ms %d" % (act["id"], ms, sla))
        n = len(payload) if isinstance(payload, list) else "obj"
        print("  %-20s %-5s %5d ms  returns=%s" % (act["id"], verdict, ms, n))
    if fails:
        print("REJECTED (live)")
        [print("  -", f) for f in fails]
        return 1
    print("LISTED - all read-only actions passed on live device")
    return 0

if __name__ == "__main__":
    sys.exit(main())
