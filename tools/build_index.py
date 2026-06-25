#!/usr/bin/env python3
"""Validate every .ircplugin in plugins/ and build index.json.

Usage:
  python3 tools/build_index.py            # validate + write index.json
  python3 tools/build_index.py --check    # validate only, fail if index.json is stale

A .ircplugin is an exported ircuitry plugin: a JSON object with `name`, `nodes` and
`connections` (and `version`/`icon`/`description` + optional `author`/`category`/`tags` for
the gallery). It extends ircuitry's own UI - menus, a side panel, dialogs, settings - so the
website shows the permissions it derives, and the app gates installing one behind a trust card.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "plugins")
INDEX_PATH = os.path.join(ROOT, "index.json")

FORBIDDEN_KEYS = {"settings", "host", "port", "nick", "password", "sasl", "saslPassword", "secrets"}
CATEGORIES = {"Panels", "AI", "Dev", "Productivity", "Utility", "Fun"}

# mirror PluginBundle.PermissionsFor in the app: the gallery shows what a plugin can actually do,
# derived from its nodes (authoritative), not from a hand-written field.
def perms_for(nodes):
    p = set()
    for n in nodes:
        t = n.get("type", "") if isinstance(n, dict) else ""
        if   t == "app.menu": p.add("menu")
        elif t == "app.toolbar": p.add("toolbar")
        elif t == "app.context": p.add("context")
        elif t == "app.command": p.add("command")
        elif t == "app.panel": p.add("panel")
        elif t in ("app.toast", "app.dialog", "app.confirm"): p.add("dialogs")
        elif t == "app.bot": p.add("control-bots")
        elif t == "app.nav": p.add("navigate")
        elif t == "app.info": p.add("app-state")
        elif t in ("app.settings", "app.opensettings"): p.add("settings")
        elif t == "ai.editor": p.add("edit-graph")
        elif t.startswith("app.graph"): p.add("edit-graph")
        elif t.startswith("container.") or t == "code.run": p.add("run-commands")
        elif t == "net.http" or t in ("ai.reply", "ai.programmer", "ai.mcp") or t.startswith("socket."): p.add("network")
    return sorted(p)

def fail(errors, f, msg): errors.append(f"{f}: {msg}")

def validate(f, m, errors):
    if not isinstance(m, dict): fail(errors, f, "top level must be a JSON object"); return
    if not str(m.get("name", "")).strip(): fail(errors, f, "missing non-empty 'name'")
    if not str(m.get("nodes") and 1 or ""): pass
    nodes = m.get("nodes")
    if not isinstance(nodes, list) or not nodes: fail(errors, f, "'nodes' must be a non-empty array"); nodes = []
    if not any(isinstance(n, dict) and n.get("type") == "app.start" for n in nodes) and \
       not any(isinstance(n, dict) and str(n.get("type", "")).startswith("app.") for n in nodes):
        fail(errors, f, "a plugin must use at least one app.* node (e.g. On Plugin Start)")
    for n in nodes:
        if not isinstance(n, dict) or "id" not in n or "type" not in n:
            fail(errors, f, "each node needs an 'id' and a 'type'"); break
    conns = m.get("connections", [])
    if not isinstance(conns, list): fail(errors, f, "'connections' must be an array")
    for k in FORBIDDEN_KEYS:
        if k in m: fail(errors, f, f"must not contain connection/secret key '{k}'")

def entry(f, m):
    nodes = m.get("nodes", [])
    cat = m.get("category", "")
    if cat not in CATEGORIES: cat = "Utility"
    return {
        "name": m.get("name", f[:-10]),
        "description": m.get("description", ""),
        "author": m.get("author", "ircuitry"),
        "version": m.get("version", "1.0.0"),
        "icon": m.get("icon", "puzzle-piece"),
        "category": cat,
        "tags": m.get("tags", []),
        "permissions": perms_for(nodes),
        "nodeCount": len(nodes),
        "connectionCount": len(m.get("connections", [])),
        "nodeTypes": sorted({n.get("type", "") for n in nodes if isinstance(n, dict)}),
        "file": f"plugins/{f}",
        "plugin": m,   # full .ircplugin so the website can copy/install with a single fetch
    }

def main():
    check = "--check" in sys.argv
    errors, seen, items = [], {}, []
    files = sorted(x for x in os.listdir(DIR) if x.endswith(".ircplugin"))
    for f in files:
        try:
            with open(os.path.join(DIR, f), encoding="utf-8") as fh: m = json.load(fh)
        except Exception as ex: fail(errors, f, f"invalid JSON: {ex}"); continue
        validate(f, m, errors)
        name = (m.get("name") or "").strip().lower()
        if name in seen: fail(errors, f, f"duplicate plugin name '{m.get('name')}' (also in {seen[name]})")
        elif name: seen[name] = f
        items.append(entry(f, m))
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} problem(s)):", file=sys.stderr)
        for e in errors: print("  - " + e, file=sys.stderr)
        sys.exit(1)
    new = json.dumps({"count": len(items), "plugins": items}, indent=2, ensure_ascii=False) + "\n"
    if check:
        old = open(INDEX_PATH, encoding="utf-8").read() if os.path.exists(INDEX_PATH) else ""
        if old != new: print("index.json is stale; run: python3 tools/build_index.py", file=sys.stderr); sys.exit(1)
        print(f"OK: {len(items)} plugins valid, index.json current"); return
    open(INDEX_PATH, "w", encoding="utf-8").write(new)
    print(f"OK: {len(items)} plugins valid, wrote index.json")

if __name__ == "__main__": main()
