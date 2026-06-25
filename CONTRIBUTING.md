# Contributing a plugin

A plugin is one file, `plugins/<Name>.ircplugin`, produced by ircuitry's **Bundle this as a
plugin...** action (More menu). Open a PR; CI runs `tools/build_index.py` and rejects an invalid
or unsafe file before it can merge.

## Format

An exported `.ircplugin` is a JSON object:

```json
{
  "format": "ircuitry.plugin.v1",
  "name": "My Plugin",
  "version": "1.0.0",
  "icon": "puzzle-piece",
  "description": "One clear sentence about what it does.",
  "author": "your-github-handle",
  "category": "Panels",
  "tags": ["panel", "handy"],
  "permissions": ["panel"],
  "nodes": [ ... ],
  "connections": [ ... ]
}
```

- `name`, `version`, `nodes`, `connections` (required) - ircuitry writes these on export.
- `description`, `author`, `category`, `tags` - gallery metadata. The app ignores them on import.
- `category` - one of: `Panels`, `AI`, `Dev`, `Productivity`, `Utility`, `Fun` (defaults to `Utility`).
- `permissions` - the website **re-derives** these from your nodes, so they're always accurate
  (you don't have to get them right by hand).

A plugin must use at least one `app.*` node (e.g. **On Plugin Start**). It must not contain
connection or secret settings (`host`, `nick`, `secrets`, ...).

## Build + check locally

```bash
python3 tools/build_index.py          # validate + rebuild index.json
python3 tools/build_index.py --check   # validate only (what CI runs)
```

## Be a good citizen

Plugins can hook the whole app, run sandboxed commands, call the network, and edit workflows. The
trust card surfaces every permission to the user, so don't try to hide anything - just build
something genuinely useful.
