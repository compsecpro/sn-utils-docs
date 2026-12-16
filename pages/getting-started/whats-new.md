---
title: "What's New in Version 10"
description: "Version 10 introduces SN Utils Pro, the Manage page, Sidekick tools, AI Command Builder, cloud sync, and more."
source: "https://snutils.com/docs/getting-started/whats-new"
section: "getting-started"
last_updated: "December 15, 2026"
---

# What's New in Version 10

> Version 10 introduces SN Utils Pro, the Manage page, Sidekick tools, AI Command Builder, cloud sync, and more.

Version 10 is the biggest SN Utils release to date. It introduces a Pro tier, a redesigned configuration experience, and a suite of new tools for professional ServiceNow work.

## The Manage Page

Settings, commands, snippets, and switches now live in a dedicated **Manage page** instead of the popup. Open it with the gear icon in the popup header or via the `/manage` slash command.

The Manage page is organized into clear tabs: Settings, Instances, Commands, Switches, Shortcuts, Snippets, and Team. Everything is easier to find and faster to configure.

[Learn more about the Manage page →](https://snutils.com/docs/guide/getting-started/basic-settings)

> **Note**
>
> The popup still provides quick access to instance tools (Update Sets, Nodes, Tables, and more). Only configuration has moved to the Manage page.

## SN Utils Pro

Version 10 introduces a Pro tier for advanced and connected workflows. Pro adds advanced productivity features, cloud sync, and team collaboration on top of the existing free feature set, which remains free to use — including for professional use.

Key Pro features:

- **Sidekick** — A floating debugging suite with seven tools
- **Code Snippets** — A searchable library of reusable code templates
- **AI Command Builder** — Create commands and snippets with context-aware AI suggestions
- **Cloud Backup & Sync** — Sync settings across devices and browsers
- **Custom Shortcuts** — Configure keyboard shortcuts for frequently used actions
- **Team Space** — Share commands and snippets with your team
- **Content Packs** — Install curated command and snippet packs from the marketplace

[Compare Free vs Pro →](https://snutils.com/docs/getting-started/community-vs-pro)

## Sidekick

Sidekick is a floating Picture-in-Picture debugging suite that stays visible alongside your ServiceNow instance. Version 10 ships with seven tools:

| Tool | What It Does |
|---|---|
| [Log Viewer](https://snutils.com/docs/guide/sidekick/log-viewer) | Trace transactions and flow executions |
| [Client State](https://snutils.com/docs/guide/sidekick/client-state) | Next Experience state inspection and UI Builder page state editing |
| [Session Inspector](https://snutils.com/docs/guide/sidekick/session-inspector) | User, roles, and session details |
| [URL Doctor](https://snutils.com/docs/guide/sidekick/url-doctor) | URL parameter management |
| [Form Analyzer](https://snutils.com/docs/guide/sidekick/form-analyzer) | Analyze form entities, fields, scratchpad, and monitor field changes in real-time |
| [Related Lists](https://snutils.com/docs/guide/sidekick/related-lists) | Discover related lists, record counts, and hidden relationships |
| [Sidekick AI](https://snutils.com/docs/guide/sidekick/sidekick-ai) | Contextual AI assistant for ServiceNow development |

Open Sidekick with `/sk` or the Sidekick button on any ServiceNow page.

[Sidekick documentation →](https://snutils.com/docs/guide/sidekick/sidekick)

## AI Command Builder

The AI Command Builder (Pro) lets you create and refine slash commands and code snippets using natural language. Describe what you need and the AI generates a complete, ready-to-save result with the right fields, variables, and code.

[AI Assistant documentation →](https://snutils.com/docs/features/ai-assistant)

## Cloud Backup & Sync

Pro users get a unified cloud backup and sync experience:

- **Incremental sync** — Only changed data is downloaded, making syncs fast and lightweight
- **Background sync** — Automatic sync aligned with the license heartbeat
- **Sync log** — Detailed toast notifications showing what changed, plus a persistent log in `debug.html`

Three independent privacy controls let you decide what gets synced:

1. **Sync Resources** — Sync commands, snippets, and switches across devices
2. **Auto-Backup** — Daily cloud backup of extension settings
3. **Usage Data** — Control analytics collection and sharing

Disable all three to run fully local (apart from license validation).

[Backup & Sync documentation →](https://snutils.com/docs/features/backup-sync)

## Slash Command Improvements

- **Switches now work in UI16** — Previously limited to the Next Experience
- **Extended time units** — More granular time-based switches
- **Safer command names** — Unsupported characters stay local-only instead of silently failing cloud sync
- **Preserved search filter** — Your filter persists after saving or selecting commands
- **Improved URL prefill** — Better detection when creating commands from open tabs

[Slash Commands documentation →](https://snutils.com/docs/guide/slash-commands/slash-commands)

## Custom Commands and Switches

Custom commands are now created through the **Commands** tab on the Manage page, using a form-based editor with a "New Custom" button. You can start blank, prefill from your open ServiceNow tabs, or start from the slash palette with `/newcmd`. Grandfathered pre-v10 JSON remains editable under **Manage > Advanced > Legacy JSON Editing**.

Custom switches have their own dedicated **Switches** tab on the Manage page.

[Custom Commands documentation →](https://snutils.com/docs/guide/slash-commands/custom-commands)

## Migration Notes

If you're upgrading from an earlier version:

- **Settings have moved** — The popup no longer has a settings tab. Use the Manage page instead (gear icon or `/manage`).
- **Data migrates automatically** — Your commands, switches, and settings are preserved during the upgrade. No manual migration needed.
- **Popup is still there** — Quick-access tools like Update Sets, Nodes, Tables, and Users remain in the popup.

## Related

- [Quick Start](https://snutils.com/docs/getting-started/quick-start) — Get up and running in 5 minutes
- [Free vs Pro](https://snutils.com/docs/getting-started/community-vs-pro) — Compare all features
- [Extension Guide](https://snutils.com/docs/guide/guide) — Deep dive into every feature
- [Manage Page](https://snutils.com/docs/guide/getting-started/basic-settings) — Central configuration hub
