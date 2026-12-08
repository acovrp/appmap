#!/usr/bin/env python3
# appmap adapter runner - executes a recorded adapter ENTIRELY on a hidden virtual display.
# Orchestrates: shell-uid executor (8797) for display ops, local tesseract for reading.
# usage: python3 adapter_run.py <adapter.json> <action_id> '<json params>' [slot]
import json, os, re, socket, subprocess, sys, time
TOK = open("/sdcard/Download/.appmap_token").read().strip()
VD = "/data/local/tmp/agent/vd.sh"

def ex(cmd, t=90):
    s = socket.create_connection(("127.0.0.1", 8797), timeout=15)
    s.sendall((TOK + "\n" + cmd + "\n").encode()); s.shutdown(socket.SHUT_WR)
    b = b""; s.settimeout(t)
    while True:
        c = s.recv(65536)
        if not c: break
        b += c
    s.close(); return b.decode(errors="replace")

def ocr(png):
    big = os.path.expanduser("~/ocr_tmp.png")
    from PIL import Image
    im = Image.open(png).convert("L")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im.save(big)
    out = subprocess.run(["tesseract", big, "stdout", "--psm", "6"],
                         capture_output=True, text=True).stdout
    try: os.remove(big)
    except OSError: pass
    return out

def main(adapter_path, action_id, params, slot=1):
    slot = str(slot)
    ad = json.load(open(adapter_path)); params = json.loads(params)
    act = next(a for a in ad["actions"] if a["id"] == action_id)
    env = open("/data/local/tmp/agent/vd%s.env" % slot).read()
    did = re.search(r"ID=(\d+)", env).group(1)
    sf = re.search(r"SF=(\d+)", env).group(1)
    log = []
    for st in act["steps"]:
        k = st["do"]
        t0 = time.time()
        if k == "open":
            pkg = st["target"]
            ex("am force-stop %s; sleep 1; am start --display %s -n $(cmd package resolve-activity --brief -c android.intent.category.LAUNCHER %s | tail -1)" % (pkg, did, pkg), 60)
        elif k == "wait":
            time.sleep(float(st.get("sec", 2)))
        elif k == "tap":
            ex("input -d %s tap %d %d" % (did, int(st["x"]), int(st["y"])), 30)
        elif k == "type":
            txt = str(params.get(st.get("arg", "query"), "")).replace(" ", "%s")
            ex("input -d %s text '%s'" % (did, txt), 30)
        elif k == "shot":
            ex("%s shot %s %s" % (VD, slot, st.get("path", "/data/local/tmp/agent/shots/ad.png")), 60)
        elif k == "ocr":
            png = st.get("path", "/data/local/tmp/agent/shots/ad.png")
            ex("%s shot %s %s" % (VD, slot, png), 60)
            text = ocr(png)
            pat = st.get("match")
            lines = [l.strip() for l in text.split("\n") if l.strip()]
            if pat:
                lines = [l for l in lines if re.search(pat, l)]
            return {"action": action_id, "params": params, "lines": lines[:int(st.get("limit", 30))],
                    "ms": int((time.time() - t0) * 1000)}
        log.append("%s %.1fs" % (k, time.time() - t0))
    return {"action": action_id, "log": log}

if __name__ == "__main__":
    p = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
    print(json.dumps(main(sys.argv[1], sys.argv[2], json.dumps(p), sys.argv[4] if len(sys.argv) > 4 else 1), indent=1))
