#!/usr/bin/env python3
# appmap guard-scan: which apps sign their API calls with device attestation?
# answer matters because credentials alone cannot satisfy a WAF/integrity token.
import json, os, re, socket, subprocess, tempfile, zipfile
TOK = open("/sdcard/Download/.appmap_token").read().strip()
MAGIC = bytes.fromhex("c61fbc03c103191f")
GUARDS = {
 "aws_waf": ["awswaf", "waf_token", "waftoken", "aws-waf-token"],
 "bouncer": ["bouncer."],
 "play_integrity": ["playintegrity", "integrity_token", "integritymanager"],
 "safetynet": ["safetynet"],
 "akamai": ["akamai", "ak_bmsc", "_abck"],
 "cloudflare": ["cf_clearance", "challenges.cloudflare"],
 "datadome": ["datadome"],
 "perimeterx": ["perimeterx", "_px"],
 "recaptcha": ["recaptcha", "hcaptcha"],
 "threatmetrix": ["threatmetrix"],
 "fingerprint": ["fingerprintjs", "device_fingerprint"],
}
def ex(cmd, t=300):
    s = socket.create_connection(("127.0.0.1", 8797), timeout=15)
    s.sendall((TOK + "\n" + cmd + "\n").encode()); s.shutdown(socket.SHUT_WR)
    b = b""; s.settimeout(t)
    while True:
        c = s.recv(65536)
        if not c: break
        b += c
    s.close(); return b.decode(errors="replace")
def strings(apk):
    out = []
    with zipfile.ZipFile(apk) as z:
        for n in z.namelist():
            if re.match(r"classes\d*\.dex$", n):
                out.append(z.read(n))
            elif n.startswith("assets/") and n.endswith((".bundle", ".hbc")):
                info = z.getinfo(n)
                if info.file_size > 4096 and z.read(n)[:8] == MAGIC:
                    p = tempfile.mktemp(suffix=".b"); open(p, "wb").write(z.read(n))
                    try:
                        from hermes_dec.parsers.hbc_file_parser import HBCReader
                        r = HBCReader(); r.read_whole_file(open(p, "rb"))
                        out.append("\x00".join([s for s in r.strings if isinstance(s, str)]).encode("utf-8", "ignore"))
                    except Exception: pass
                    finally:
                        try: os.remove(p)
                        except OSError: pass
    return b"\n".join(out).lower()
def main():
    pkgs = [l.strip() for l in open("/sdcard/Download/_guard_list.txt") if l.strip()]
    res = {}
    for i, pkg in enumerate(pkgs, 1):
        apk = "/sdcard/Download/apks/" + pkg + ".apk"
        if "COPIED" not in ex("p=$(pm path %s 2>/dev/null | head -1 | sed 's/package://'); [ -n \"$p\" ] && cp \"$p\" %s && echo COPIED" % (pkg, apk)):
            print("%d/%d %-40s SKIP" % (i, len(pkgs), pkg), flush=True); continue
        try:
            body = strings(apk)
        except Exception as e:
            print("%d/%d %-40s ERR %s" % (i, len(pkgs), pkg, str(e)[:30]), flush=True); continue
        finally:
            try: os.remove(apk)
            except OSError: pass
        found = [k for k, pats in GUARDS.items() if any(p.encode() in body for p in pats)]
        res[pkg] = found
        print("%d/%d %-40s %s" % (i, len(pkgs), pkg, ",".join(found) or "NO_GUARD_MARKER"), flush=True)
    json.dump(res, open("/sdcard/Download/guards.json", "w"), indent=1)
    print("GUARD_SCAN_DONE", flush=True)
if __name__ == "__main__":
    main()
