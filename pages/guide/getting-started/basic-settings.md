---
title: "Settings & Manage Page"
description: "Configure SN Utils through the Manage page, the central hub for settings, commands, snippets, and more."
source: "https://snutils.com/docs/guide/getting-started/basic-settings"
section: "guide"
last_updated: "October 16, 2026"
---

# Settings & Manage Page

> Configure SN Utils through the Manage page, the central hub for settings, commands, snippets, and more.

Before diving into the features, there are a few important things to set up.

## Reload After Installing or Changing Settings

If you've just installed SN Utils, be sure to reload the page. SN Utils can only work its magic when it knows the current page context.

> **Default**
>
> Updates are automatically pushed. If SN Utils stops working, you may have just received an update. Usually, reloading the page or restarting the browser fixes the issue.

See the [Settings Reference](https://snutils.com/docs/guide/getting-started/settings-reference) for every global setting, its current label and location, and how to disable individual features.

## The Manage Page

The Manage page is the central hub for configuring SN Utils. Open it by clicking the gear icon in the popup header, or via the `/manage` slash command.

The Manage page is organized into the following sections:

### Settings

The default tab. Configure core extension behavior:

- **Technical Names**: Shows field and table names on forms and lists
- **Table/Form Quick-access Pill** (Pro): Keeps a compact table-actions pill in classic form and list headers; its menu can toggle full technical names
- **VS Code Integration**: Adds VS Code integration buttons to script fields
- **Header Pickers**: Adds convenient pickers to the ServiceNow header
- **Reduce Motion** (under Enduser Preferences): Minimizes SN Utils animations and effects (fades, celebrations). Useful on VDI or remote desktop sessions where animations feel heavy. The OS-level reduce-motion preference is always respected too.

**Clean UI** suppresses added SN Utils UI elements. Leave it off when you want the normal form and list enhancements.

**Sub-tabs:**

- **Backup & Sync** (Pro): Configure automatic backups and sync across devices
- **Advanced**: Additional configuration options
- **Trust & Security**: Manage trusted instances and security settings

### Instances

Manage your ServiceNow instances. View connected instances, configure per-instance settings, and control where the extension is active.

### Commands

View, create, and manage your slash commands. Includes a **Marketplace** sub-tab for installing curated Content Packs. See [Custom Commands](https://snutils.com/docs/guide/slash-commands/custom-commands) and [Getting Started with Slash Commands](https://snutils.com/docs/guide/slash-commands/getting-started).

### Switches

Manage command switches — toggleable flags that modify slash command behavior. See [Switches](https://snutils.com/docs/guide/slash-commands/switches).

### Shortcuts (Pro)

Configure custom keyboard shortcuts for frequently used actions. See [Keyboard Shortcuts](https://snutils.com/docs/guide/slash-commands/shortcuts) for the full guide.

### Snippets (Pro)

View, create, and manage your code snippets. Includes a **Marketplace** sub-tab for installing snippet packs. See [Snippets Overview](https://snutils.com/docs/guide/snippets/snippets) and [Creating Snippets](https://snutils.com/docs/guide/snippets/creating-snippets).

### Team (Pro)

Share commands and snippets with your team. See [Sharing](https://snutils.com/docs/features/sharing).

## Privacy and Data

Pro users have three independent privacy controls on the Manage page:

- **Sync Resources** (Settings > Backup & Sync): Syncs snippets, commands, and switches across devices via the cloud. On by default — disable to keep everything local only.
- **Usage Data** (Settings or Usage Dashboard): Controls usage statistics collection and sharing. Three modes — *Collect & Share* (default), *Collect Only*, or *Off*.
- **Auto-Backup** (Settings > Backup & Sync): Daily cloud backup of your extension settings. On by default — disable to prevent any settings snapshots from being uploaded.

These controls do not disable licensing traffic or every connected feature. Review [Data flows & privacy controls](https://snutils.com/security/data-flows) for the remaining connections and controls.

For a full breakdown of usage data behavior and storage keys, see [Usage Data](https://snutils.com/docs/features/usage-data).

## Browser Extension Settings

Be aware of the browser's own extension settings page. On Chrome, access it via `chrome://extensions`. Here you can:

- Enable **Developer mode** to access the Update button
- Control where the extension is allowed to run (OnPrem version only)
- Allow SN Utils in **Incognito mode**

### Keyboard Shortcuts

A limited set of built-in shortcuts can be configured via `chrome://extensions/shortcuts`:

Common shortcuts include:

- Open the popup
- Trigger slash commands
- Toggle technical names

[Continue to the Extension Guide](https://snutils.com/docs/guide/guide)
