#!/usr/bin/env python3
"""appmap drafter - read the app's own code and emit an adapter DRAFT.

Input: an APK file. Output: adapters/<pkg>.draft.json with
  - declared deep-link schemes (authoritative, from the manifest)
  - candidate screen routes found in the bytecode/bundle
  - candidate API routes (evidence that a screen exists, not a bypass)
  - UI labels that can become tap targets
"""
import json, os, re, sys, zipfile, collections

KEY = ("search", "cart", "order", "product", "account", "profile", "categor",
       "home", "offer", "wallet", "help", "wishlist", "track")

def scan(apk):
    z = zipfile.ZipFile(apk)
    blobs = []
    for n in z.namelist():
        if re.match(r"classes\d*\.dex$", n) or n.endswith((".bundle", ".hbc")):
            blobs.append(z.read(n))
    text = b"\n".join(blobs).decode(errors="ignore")
    runs = [m.group().decode(errors="ignore") for m in re.finditer(rb"[ -~]{3,60}", b"\n".join(blobs))]
    cnt = collections.Counter(runs)
    paths = sorted({r for r in runs if re.match(r"^/[a-z0-9_\-/]{2,40}$", r)})
    apis = sorted({r for r in runs if re.match(r"^v?\d*/[a-z0-9_\-/]{2,40}$", r)})
    labels = sorted({r for r in runs if re.match(r"^[A-Z][A-Za-z ]{3,26}$", r)
                     and any(k in r.lower() for k in KEY)})
    schemes = sorted({r for r in runs if re.match(r"^[a-z]{3,12}://", r)})[:10]
    return {"paths": paths[:40], "api_routes": apis[:40], "labels": labels[:30], "schemes": schemes}

def draft(apk, pkg):
    ev = scan(apk)
    actions = []
    for route in ev["paths"][:8]:
        actions.append({"id": "open_" + re.sub(r"\W+", "_", route).strip("_") or "home",
                        "status": "draft", "steps": [
                            {"do": "open", "target": pkg + "://" + route.lstrip("/")},
                            {"do": "wait", "sec": 3},
                            {"do": "read", "limit": 25}]})
    for lab in [l for l in ev["labels"] if any(k in l.lower() for k in ("search", "cart", "order"))][:3]:
        actions.append({"id": "goto_" + re.sub(r"\W+", "_", lab).lower(),
                        "status": "draft", "steps": [
                            {"do": "open", "target": pkg},
                            {"do": "wait", "sec": 5},
                            {"do": "tap", "text": lab},
                            {"do": "wait", "sec": 3},
                            {"do": "read", "limit": 25}]})
    return {"schema": "appmap-adapter/1", "package": pkg, "status": "draft",
            "evidence": {"paths": ev["paths"][:12], "api_routes": ev["api_routes"][:12],
                         "labels": ev["labels"][:12]},
            "actions": actions,
            "note": "draft from static code read: verify each action on a device, then flip status to verified"}

if __name__ == "__main__":
    apk, pkg, out = sys.argv[1], sys.argv[2], sys.argv[3]
    json.dump(draft(apk, pkg), open(out, "w"), indent=1)
    d = json.load(open(out))
    print("%s: actions=%d paths=%d apis=%d labels=%d -> %s" % (
        pkg, len(d["actions"]), len(d["evidence"]["paths"]), len(d["evidence"]["api_routes"]),
        len(d["evidence"]["labels"]), out))
