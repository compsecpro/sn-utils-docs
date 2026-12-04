---
title: "ScriptSync (VS Code)"
description: "Edit ServiceNow scripts in VS Code with real-time sync, AI agent support, and a file-based API: no copy-pasting between browser and editor."
source: "https://snutils.com/docs/guide/scriptsync/scriptsync"
section: "guide"
last_updated: "November 17, 2026"
---

# ScriptSync (VS Code)

> Edit ServiceNow scripts in VS Code with real-time sync, AI agent support, and a file-based API: no copy-pasting between browser and editor.

ScriptSync connects your ServiceNow instance to VS Code, letting you edit scripts in a full-featured IDE. With focus in the VS Code editor, Ctrl/Cmd+S saves and syncs the linked file to ServiceNow by default. Changes made by external tools are queued for review by default.

ScriptSync detects changes made by Cursor, GitHub Copilot, Windsurf, or any tool that modifies linked files on disk. These appear in **Pending Saves**: click **Sync Now** when ready, or configure an auto-sync delay. See [AI Agent Support](https://snutils.com/docs/guide/scriptsync/ai-agent-support#pending-saves-queue).

*Edit a ServiceNow script in VS Code while ScriptSync keeps the browser connection available.*

## Why Use ScriptSync?

- **Full IDE experience**: Syntax highlighting, IntelliSense, multi-cursor editing, and all VS Code extensions
- **Save to sync**: Explicit saves in VS Code send linked files to ServiceNow immediately
- **AI agent support**: Review external file changes in Pending Saves before syncing, or enable a delay for automatic sync
- **File-based Agent API**: AI agents can query records, create artifacts, and control sync programmatically
- **Widget development**: Edit Service Portal widget HTML, CSS, client script, and server script as separate files
- **No copy-paste**: Stop switching between browser tabs and VS Code. Just save and it's synced.
- **Version control friendly**: Your scripts are local files, so you can use Git for versioning

## How It Works

1. Install the [sn-scriptsync VS Code extension](https://marketplace.visualstudio.com/items?itemName=arnoudkooicom.sn-scriptsync)
2. Click the ScriptSync save icon next to a script field in ServiceNow
3. The helper tab connects to VS Code and opens the script as a local file
4. Edit in VS Code and save with Ctrl/Cmd+S to sync. External edits and auto-saves enter Pending Saves by default. See [Which saves sync?](https://snutils.com/docs/guide/scriptsync/vscode-sync#which-saves-sync).

ScriptSync works with any script field in ServiceNow: Business Rules, Client Scripts, UI Actions, Script Includes, Scheduled Jobs, and more.

## File Structure

Files are stored in a clean, organized structure:

```
instancename/scopename/tablename/recordname.field.extension
```

For example: `myinstance/global/sys_script_include/MyUtils.script.js`

Tables like `sp_widget` get their own folder with multiple files per widget (HTML, CSS, client script, server script).

## In This Section

- [VS Code Sync](https://snutils.com/docs/guide/scriptsync/vscode-sync): Installation, configuration, and basic sync workflow
- [Widget Development](https://snutils.com/docs/guide/scriptsync/widgets): Service Portal widget development with separate HTML/CSS/JS files
- [AI Agent Support](https://snutils.com/docs/guide/scriptsync/ai-agent-support): AI coding assistants, file-based Agent API, and automated sync
- [Browser Debugger Capture](https://snutils.com/docs/guide/scriptsync/browser-debugger): Set up approval-free screenshots, console and network capture, and native dialog handling
