#!/usr/bin/env python3
"""appmap MCP server - one surface for EVERY app on the phone.

Lane A (fast, typed): AppFunctions OS registry -> appmap_call (160-430 ms, no GUI)
Lane B (universal): accessibility tree -> appmap_screen / tap / type / key / open
                    works for any app that renders, including apps with zero functions.
Exec: shell uid via 127.0.0.1:8797 (token gated). Auth: X-Api-Key or ?key=.
"""
import json, os, socket, re, shlex, urllib.parse, xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

EXEC = (os.environ.get("APPMAP_EXEC_HOST", "127.0.0.1"), int(os.environ.get("APPMAP_EXEC_PORT", "8797")))
TOKEN_FILE = os.environ.get("APPMAP_TOKEN_FILE", "/sdcard/Download/.appmap_token")
BIND = os.environ.get("APPMAP_BIND", "127.0.0.1")
PORT = int(os.environ.get("APPMAP_PORT", "8798"))
ROOT = os.path.dirname(os.path.abspath(__file__))
SNAP = {"nodes": [], "ts": 0, "pkg": ""}

def token():
    for p in (TOKEN_FILE, "/sdcard/Android/data/com.niki914.zafiro/files/exec/token"):
        try:
            v = open(p).read().strip()
            if v: return v
        except Exception: pass
    return ""

def sh(script, timeout=60, maxout=2_000_000):
    t = token()
    if not t: return "ERROR: executor token missing"
    try:
        s = socket.create_connection(EXEC, timeout=min(timeout, 15))
        s.sendall((t + "\n" + script + "\n").encode())
        try: s.shutdown(socket.SHUT_WR)
        except OSError: pass
        buf = b""
        s.settimeout(timeout)
        while len(buf) < maxout:
            c = s.recv(65536)
            if not c: break
            buf += c
        s.close()
        return buf.decode(errors="replace")[:maxout]
    except Exception as e:
        return "ERROR: %s" % e

# ---------- Lane A ----------
def parse_registry():
    raw = sh("cmd app_function list-app-functions", 60)
    try: data = json.loads(raw[raw.index("{"):])
    except Exception: return None
    reg = {}
    for pkg, entries in data.items():
        b = []
        for e in entries:
            st = e.get("AppFunctionStaticMetadata-" + pkg)
            if not st: continue
            fid = (st.get("functionId") or [""])[0]
            b.append({"id": fid, "name": (st.get("schemaName") or [fid])[0],
                      "category": (st.get("schemaCategory") or [""])[0],
                      "enabled": bool((st.get("enabledByDefault") or [False])[0]),
                      "params": [((p.get("name") or [""])[0]) +
                                 ("" if (p.get("isRequired") or [False])[0] else "?")
                                 for p in (st.get("parameters") or []) if (p.get("name") or [""])[0]]})
        if b: reg[pkg] = b
    return reg

# ---------- Lane B ----------
def wake():
    """Screen-off/dozing is the #1 cause of an empty dump. Wake + dismiss keyguard first."""
    st = sh("dumpsys power | grep -m1 'mWakefulness='", 20)
    if "Awake" not in st:
        sh("input keyevent 224; sleep 0.6; wm dismiss-keyguard; sleep 0.6", 25)
        import time as _t; _t.sleep(0.4)
    return st.strip()

def dump_tree():
    wake()
    sh("uiautomator dump /data/local/tmp/appmap_ui.xml >/dev/null 2>&1")
    xml = sh("cat /data/local/tmp/appmap_ui.xml", 30, 400000)
    if not xml.startswith("<?xml"): return None
    try: root = ET.fromstring(xml)
    except Exception: return None
    from collections import Counter
    nodes = []
    pkgs = Counter(n.get("package", "") for n in root.iter("node") if n.get("package"))
    pkg = pkgs.most_common(1)[0][0] if pkgs else ""
    for n in root.iter("node"):
        t = (n.get("text") or "").strip()
        d = (n.get("content-desc") or "").strip()
        cls = (n.get("class") or "").split(".")[-1]
        rid = (n.get("resource-id") or "").split("/")[-1]
        clickable = n.get("clickable") == "true"
        editable = cls in ("EditText",) or n.get("focusable") == "true" and "Edit" in cls
        scrollable = n.get("scrollable") == "true"
        if not (t or d or clickable or cls in ("EditText", "Button", "ImageButton", "Switch", "CheckBox")): continue
        b = n.get("bounds") or ""
        m = re.findall(r"-?\d+", b)
        if len(m) < 4: continue
        x1, y1, x2, y2 = map(int, m[:4])
        if x2 - x1 < 4 or y2 - y1 < 4: continue
        nodes.append({"i": len(nodes) + 1, "text": t, "desc": d, "cls": cls, "id": rid,
                      "click": clickable, "edit": editable, "scroll": scrollable,
                      "cx": (x1 + x2) // 2, "cy": (y1 + y2) // 2})
        if len(nodes) >= 120: break
    SNAP.update({"nodes": nodes, "pkg": pkg, "ts": __import__("time").time()})
    return nodes, pkg

def render(nodes, pkg):
    lines = ["pkg=%s  elements=%d  (tap by index)" % (pkg or "?", len(nodes))]
    for n in nodes:
        tag = "EDIT" if n["edit"] else ("TAP " if n["click"] else "TXT ")
        label = n["text"] or n["desc"] or ("#%s" % n["id"] if n["id"] else n["cls"])
        lines.append("%3d %s %-42s %s" % (n["i"], tag, label[:42].replace("\n", " "),
                                          ("id=" + n["id"]) if n["id"] else ""))
    return "\n".join(lines)

def q(s): return "'" + str(s).replace("'", "'\\''") + "'"

TOOLS = [
 {"name": "appmap_summary", "description": "Live map of this phone: Android version, package counts, every app that exposes callable AppFunctions.",
  "inputSchema": {"type": "object", "properties": {}}},
 {"name": "appmap_functions", "description": "List callable AppFunctions (id, category, params) for one package or all.",
  "inputSchema": {"type": "object", "properties": {"package": {"type": "string"}}}},
 {"name": "appmap_find", "description": "Search the map by keyword: function names, categories, package names, deep-link schemes.",
  "inputSchema": {"type": "object", "properties": {"keyword": {"type": "string"}}, "required": ["keyword"]}},
 {"name": "appmap_call", "description": "Execute an AppFunction inside an app and return its JSON result. No GUI. Fast lane.",
  "inputSchema": {"type": "object", "properties": {"package": {"type": "string"}, "function": {"type": "string"},
    "parameters": {"type": "string"}, "timeout": {"type": "integer"}}, "required": ["package", "function"]}},
 {"name": "appmap_schemes", "description": "Deep-link schemes and launcher activity for a package.",
  "inputSchema": {"type": "object", "properties": {"package": {"type": "string"}}, "required": ["package"]}},
 {"name": "appmap_apps",
  "description": "Index of EVERY installed app with its capability tier and lane: typed (callable now via appmap_call), intent (has a deep link, open directly), ui (screen lane). Search by keyword or filter by tier.",
  "inputSchema": {"type": "object", "properties": {"keyword": {"type": "string"}, "tier": {"type": "string"}, "limit": {"type": "integer"}}}},
 {"name": "appmap_open", "description": "Launch an app by package, or open a deep link. Universal lane entry point.",
  "inputSchema": {"type": "object", "properties": {"target": {"type": "string", "description": "package name or uri"}},
    "required": ["target"]}},
 {"name": "appmap_screen", "description": "Read the current screen as a numbered list of interactive elements (text, id, class, tap/in edit). Works for ANY app, including apps with no AppFunctions.",
  "inputSchema": {"type": "object", "properties": {}}},
 {"name": "appmap_tap", "description": "Tap an element from the last appmap_screen by index, or by visible text, or by x/y.",
  "inputSchema": {"type": "object", "properties": {"index": {"type": "integer"}, "text": {"type": "string"},
    "x": {"type": "integer"}, "y": {"type": "integer"}}}},
 {"name": "appmap_type", "description": "Type text. Optionally tap an index first to focus the field.",
  "inputSchema": {"type": "object", "properties": {"index": {"type": "integer"}, "text": {"type": "string"}}, "required": ["text"]}},
 {"name": "appmap_key", "description": "Send a key: back, home, enter, recents, or a raw keycode.",
  "inputSchema": {"type": "object", "properties": {"key": {"type": "string"}}, "required": ["key"]}},
]

KEYS = {"back": 4, "home": 3, "enter": 66, "recents": 187, "tab": 61, "delete": 67}

def run_tool(name, a):
    if name == "appmap_summary":
        reg = parse_registry()
        if reg is None: return "registry unavailable"
        tot = sum(len(v) for v in reg.values())
        out = ["%d callable functions across %d apps" % (tot, len(reg))]
        for p in sorted(reg, key=lambda k: -len(reg[k])):
            out.append("  %-45s %d" % (p, len(reg[p])))
        return "\n".join(out)
    if name == "appmap_functions":
        reg = parse_registry() or {}
        pkg = (a.get("package") or "").strip()
        if pkg: reg = {pkg: reg.get(pkg, [])}
        out = []
        for p in sorted(reg):
            out.append("%s [%d]" % (p, len(reg[p])))
            for f in reg[p]:
                out.append("   %-40s %-16s %s(%s)" % (f["name"], f["category"],
                           "on" if f["enabled"] else "off", ", ".join(f["params"])))
        return "\n".join(out) or "no functions"
    if name == "appmap_find":
        kw = (a.get("keyword") or "").lower()
        reg = parse_registry() or {}
        hits = []
        for p, fns in reg.items():
            if kw in p.lower(): hits.append("APP  %s (%d tools)" % (p, len(fns)))
            for f in fns:
                if kw in (f["name"] + " " + f["category"] + " " + " ".join(f["params"])).lower():
                    hits.append("FN   %s#%s (%s)" % (p, f["name"], ", ".join(f["params"])))
        for line in sh("cmd package list packages -3", 45).splitlines():
            p = line.replace("package:", "").strip()
            if p and kw in p.lower(): hits.append("APP  " + p)
        return "\n".join(sorted(set(hits))[:40]) or ("no map entry for %r" % kw)
    if name == "appmap_call":
        pkg, fn = a.get("package"), a.get("function")
        if not pkg or not fn: return "need package and function"
        to = int(a.get("timeout") or 25)
        out = sh("cmd app_function execute-app-function --package %s --function %s --parameters %s --timeout-duration %d"
                 % (pkg, q(fn), q(a.get("parameters") or "{}"), to), to + 15)
        try:
            d = json.loads(out[out.index("{"):])
            v = d.get("androidAppfunctionsReturnValue")
            if isinstance(v, list) and len(v) == 0:
                return json.dumps({"status": "empty", "count": 0,
                                   "hint": "no items. Measured cause: default parameters (e.g. withinDays=0). Retry with explicit params before calling it logged-out or broken.",
                                   "raw": d})
        except Exception: pass
        return out
    if name == "appmap_schemes":
        pkg = a.get("package")
        if not pkg: return "need package"
        out = sh("dumpsys package %s" % pkg, 45)
        sch = sorted(set(l.split('"')[1] for l in out.splitlines() if 'Scheme: "' in l))
        return json.dumps({"package": pkg, "schemes": sch})
    if name == "appmap_apps":
        import time as _t
        path = os.environ.get("APPMAP_REGISTRY", "/sdcard/Download/appmap-sdk/registry.json")
        try:
            reg = json.load(open(path))
        except Exception as e:
            return "ERROR reading index: %s" % e
        kw = (a.get("keyword") or "").lower()
        tier = (a.get("tier") or "").lower()
        lim = int(a.get("limit") or 60)
        rows = [x for x in reg["apps"]
                if (not tier or x["tier"] == tier)
                and (not kw or kw in x["package"].lower() or any(kw in s.lower() for s in x.get("schemes", [])))]
        head = "index: %d apps (typed=%d intent=%d ui=%d) generated %s | showing %d" % (
            reg["count"], reg["tiers"]["typed"], reg["tiers"]["intent"], reg["tiers"]["ui"], reg["generated"], min(len(rows), lim))
        lines = [head]
        for x in rows[:lim]:
            lines.append("%-6s %-40s %s" % (x["tier"], x["package"], x.get("hint", "")))
        return "\n".join(lines)
    if name == "appmap_open":
        t = (a.get("target") or "").strip()
        if not t: return "need target"
        if "://" in t or t.startswith(("sms:", "tel:", "mailto:")):
            return sh("am start -a android.intent.action.VIEW -d %s" % q(t), 30).strip() or "sent"
        cmd = ("c=$(cmd package resolve-activity --brief -c android.intent.category.LAUNCHER %s | tail -1); "
               "am start -n \"$c\"" % t)
        return (sh(cmd, 40).strip().splitlines() or ["launched"])[-1]
    if name == "appmap_screen":
        r = dump_tree()
        if not r: return "ERROR: could not dump UI"
        nodes, pkg = r
        return render(nodes, pkg)
    if name == "appmap_tap":
        idx = a.get("index"); txt = a.get("text")
        if idx:
            n = next((x for x in SNAP["nodes"] if x["i"] == int(idx)), None)
            if not n: return "index %s not in last snapshot - call appmap_screen again" % idx
            sh("input tap %d %d" % (n["cx"], n["cy"]), 20)
            return "tapped %d (%s) at %d,%d" % (n["i"], (n["text"] or n["desc"] or n["id"] or n["cls"])[:40], n["cx"], n["cy"])
        if txt:
            n = next((x for x in SNAP["nodes"] if txt.lower() in (x["text"] or x["desc"] or "").lower()), None)
            if not n: return "no element matching %r - call appmap_screen" % txt
            sh("input tap %d %d" % (n["cx"], n["cy"]), 20)
            return "tapped %r at %d,%d" % (txt, n["cx"], n["cy"])
        if a.get("x") is not None and a.get("y") is not None:
            sh("input tap %d %d" % (int(a["x"]), int(a["y"])), 20)
            return "tapped %s,%s" % (a["x"], a["y"])
        return "need index | text | x+y"
    if name == "appmap_type":
        if a.get("index"):
            n = next((x for x in SNAP["nodes"] if x["i"] == int(a["index"])), None)
            if not n: return "index not in snapshot"
            sh("input tap %d %d" % (n["cx"], n["cy"]), 20)
        t = str(a.get("text") or "")
        sh("input text %s" % q(t.replace(" ", "%s")), 25)
        return "typed %d chars" % len(t)
    if name == "appmap_key":
        k = str(a.get("key") or "").lower()
        code = KEYS.get(k, k if k.isdigit() else None)
        if code is None: return "unknown key"
        sh("input keyevent %s" % code, 20)
        return "key %s" % k
    return "unknown tool"

class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def _auth(self):
        u = urllib.parse.urlparse(self.path)
        k = self.headers.get("X-Api-Key") or urllib.parse.parse_qs(u.query).get("key", [""])[0]
        return bool(k) and k == token()
    def _send(self, o, c=200):
        b = json.dumps(o).encode()
        self.send_response(c)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(b)
    def do_GET(self):
        if not self._auth(): return self._send({"error": "unauthorized"}, 401)
        return self._send({"status": "ok", "server": "appmap", "tools": [t["name"] for t in TOOLS]})
    def do_POST(self):
        if not self._auth(): return self._send({"error": "unauthorized"}, 401)
        n = int(self.headers.get("Content-Length") or 0)
        try: req = json.loads(self.rfile.read(n) or b"{}")
        except Exception: return self._send({"jsonrpc": "2.0", "error": {"code": -32700, "message": "parse error"}, "id": None}, 400)
        m, rid = req.get("method"), req.get("id")
        if m == "initialize":
            return self._send({"jsonrpc": "2.0", "id": rid, "result": {
                "protocolVersion": req.get("params", {}).get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "appmap", "version": "1.1.0"}}})
        if m in ("notifications/initialized", "initialized"):
            self.send_response(202); self.send_header("Content-Length", "0"); self.end_headers(); return
        if m == "tools/list":
            return self._send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        if m == "tools/call":
            p = req.get("params") or {}
            try:
                txt = run_tool(p.get("name"), p.get("arguments") or {})
                return self._send({"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": txt}], "isError": False}})
            except Exception as e:
                return self._send({"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": "ERROR: %s" % e}], "isError": True}})
        return self._send({"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "method not found"}}, 404)

if __name__ == "__main__":
    print("appmap MCP v1.1 on %s:%d" % (BIND, PORT), flush=True)
    ThreadingHTTPServer((BIND, PORT), H).serve_forever()
