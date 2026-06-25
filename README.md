# ircuitry community plugins

Shareable **`.ircplugin`** plugins for [ircuitry](https://github.com/ircuitry/ircuitry), the visual
automation builder. A plugin extends ircuitry **itself** - it adds menu items, toolbar buttons,
right-click actions, Cmd+K commands, **its own docked side panel**, dialogs and a settings screen -
and it works across every tab, without a bot tab of its own.

> Browse and install: **https://ircuitry.github.io/plugins**

A plugin is one file: a workflow graph built from the `app.*` nodes (plus any other nodes), exported
with **Bundle this as a plugin...** in ircuitry. It carries no server, nick, or secret settings.

## Install one

1. **One-click (in-app):** on the [website](https://ircuitry.github.io/plugins), hit **Install** -
   ircuitry opens a **trust card** listing exactly what the plugin can do (its permissions), then
   installs + enables it. Needs ircuitry installed (Windows, macOS or Linux).
2. **Download** the `.ircplugin` and **double-click it** (or drop it on ircuitry) - same trust card.

A dropped-in plugin never runs until you approve it on the trust card; disabling one sticks across
restarts. Manage them under **More -> Plugins...**.

> Plugins can run sandboxed commands, call the network, or edit your workflows - the trust card spells
> this out per plugin. Review it before approving.

## What's here

| Plugin | What it does |
| --- | --- |
| **AI Assistant** | A chat side panel for any OpenAI-compatible model. It can view + edit your workflows, streams what it's doing, and has a settings modal (base URL / model / API key from your saved secrets). |
| **Terminal** | A bottom-docked terminal, like VS Code: type a command, it runs in an isolated container and prints the output. |
| **Pilot** | A "Bot status" toolbar button + Cmd+K commands to jump between bots and restart the current one. |
| **Pilot Panel** | A right-docked status panel: active bot, a Restart button, and a typing-speed slider. |

## Contribute

Build a plugin, export it, and open a PR adding `plugins/<Name>.ircplugin`. CI runs
`tools/build_index.py`, which validates it and rebuilds `index.json` (including the permissions it
derives from your nodes). See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT licensed. Be kind; don't ship anything sneaky - the trust card will expose it anyway.
