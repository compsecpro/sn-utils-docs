---
title: "VS Code Sync"
description: "Sync ServiceNow scripts with VS Code and troubleshoot Pending Saves, Upgrade Required, escaped widget HTML, Brave connections, and Safari User Not Authenticated errors."
source: "https://snutils.com/docs/guide/scriptsync/vscode-sync"
section: "guide"
last_updated: "November 17, 2026"
---

# VS Code Sync

> Sync ServiceNow scripts with VS Code and troubleshoot Pending Saves, Upgrade Required, escaped widget HTML, Brave connections, and Safari User Not Authenticated errors.

sn-scriptsync enables real-time synchronization between ServiceNow scripts and VS Code.

## Installing in VS Code

Search for "sn utils" or "scriptsync" in the Extensions panel and install it.

### Configuration

Check the auto-start setting:

Create a folder matching the setting name (default: `scriptsync`). When you open this folder in VS Code, the WebSocket server automatically starts.

After opening the folder, you'll see the status in the VS Code status bar.

Click to start or stop the server manually.

## Basic Usage

In SN Utils settings, ensure *Enable sn-scriptsync buttons (VS Code)* is checked.

Open a script record (try `/si creatorconutils`):

### Workflow

1. **Click the save icon** next to the script field
2. **Helper tab opens** - Acts as a proxy between the instance and VS Code via WebSocket
3. **Script syncs to VS Code** - Stored in: `instance/scopename/tablename/fieldname.extension`
4. **Edit in VS Code** - Make changes and press Ctrl+S / Cmd+S
5. **Changes sync back** - Updates appear instantly in ServiceNow

### Which Saves Sync

Only **Ctrl+S / Cmd+S with focus in the file editor** pushes it to the instance. Pressing Save with focus in the terminal, Search or Explorer does not push the active file. Other saves wait in the **Pending Saves** panel until you sync them there with **Sync Now** or the per-file check mark:

- **Save All**
- **A rename across files** (F2), which VS Code saves automatically in every file it changed, including files of other instances
- **Auto save**
- **Saves made by another extension**

These held saves are never pushed by the auto-sync timer or by an AI agent. Requires sn-scriptsync 4.9.15 or later.

- **Prefer to push only from Pending Saves?** Turn off **Ctrl+S / Cmd+S syncs the file** in the sn-scriptsync Settings.
- **Rebound your Save key or use a Vim extension?** Bind it to the **sn-scriptsync: Save & Sync** command.
- **Saving from the editor's Find box:** Ctrl+S / Cmd+S saves locally and puts the file in Pending Saves. Return focus to the editor text and press Ctrl+S / Cmd+S to sync it.
- **Older sn-scriptsync versions** do not say which saves came from Ctrl+S, so the helper tab asks you to review their saves before pushing them. When several arrive together, none are selected until you pick them.
- **Helper reviews stay current:** a newer ScriptSync change to the same fields removes the older review, and replacement contents need a fresh selection. Disconnecting the tool discards its pending helper reviews; send those saves again to review them after reconnecting.

### Confirmed Saves

A file stays in **Pending Saves**, shown as syncing, until the instance confirms the save. It leaves the panel only on a confirmed save. A refused save stays, held, with the reason next to the file: an expired session, an ACL refusal, or a save you discarded in the helper tab. The same happens when no answer arrives within 30 seconds or the helper tab disconnects; fix the cause and sync the file again with the check mark.

- **Expired session:** the helper tab refreshes the session token once and retries the save, under the same rules as automatic token refresh (a trusted bridge, within 20 hours of a manual `/token`, an open tab of the instance). Without a fresh token the save fails and stays in the panel; run `/token` and sync it again.
- **Edits during a sync:** a change you make while a save is in flight stays pending; the earlier save's confirmation never removes it. A second push of the same record waits for the first answer.
- **Variables and Flow action scripts** are confirmed the same way.
- Requires sn-scriptsync 4.9.17 and the SN Utils release after 10.2.7. With an older SN Utils the panel removes files when they are sent, as before, and says so once.

### First-Time Instance Approval

The first time you sync from an instance, you need to approve connectivity in the helper tab:

1. Helper tab icon turns red when attention needed
2. Approve connectivity (one-time per instance)
3. Activity log shows all sync operations

After approval, the instance is saved and future syncs work automatically.

The approval dialog also has an **Automatic token refresh** switch for the instance. It is on by default and can be changed later in the **Instances** tab; see [Staying connected after a restart](https://snutils.com/docs/guide/scriptsync/ai-agent-support#staying-connected-after-a-restart).

### The Connectivity Strip

The top of the helper tab shows a modem-style LED strip: the connected editor (VS Code, Cursor) and every instance that exchanged traffic this session, with LEDs that flicker on activity. Click the strip to expand per-instance details (actions, last activity) and to reach:

- **Pause agents** — one click blocks incoming AI-agent commands (they get a clear "paused" reply) while your own editor saves keep working; click again to resume.
- **Connect an agent** (Pro) — copies a short instruction block that lets any AI agent (Claude Code, Codex, Windsurf) connect to ScriptSync; see [AI Agent Support](https://snutils.com/docs/guide/scriptsync/ai-agent-support).
- **Manage** — jumps to the Instances tab with the full allow/block lists.

The animations respect the SN Utils Reduce Motion setting.

### Write History

The helper tab keeps a history of every write it sends to an instance: saves from VS Code, queued file changes, agent requests and `snu` commands. It works without Debug Logging and survives closing the tab.

Each entry records:

- the time, instance, table, record and field names
- how the write started: Ctrl+S (Save & Sync), a sync from Pending Saves, a save you approved in the helper tab, a queued file change, an agent request or a manual command
- the connected tool: VS Code or SN Utils CLI
- the HTTP result

Script contents, tokens, cookies and query strings are never stored. The latest 5,000 entries are kept in your browser profile.

Open the helper tab's **Settings** tab and click **View write history** to see it, newest first. Filter by text, instance, tool or result, and click a record to open it on the instance. The viewer shows the latest 500 matching writes; **Export** saves the full history as a JSON file. **Clear history** removes it.

A few things to keep in mind when reading it:

- An HTTP result shows that the instance answered. It does not prove every change was applied, for example inside a background script.
- An entry without a result was interrupted before the instance answered.
- Changes made in the ServiceNow UI or through another browser profile do not appear.
- The tool shows which program sent the write. It does not show whether a person or an AI agent started a `snu` command.

## Load All Scope Scripts

Instead of syncing files one by one, pull in all scripts for a scope:

1. Click the **sn-scriptsync icon** in the VS Code activity bar
2. Click **Load Scope** at the bottom
3. Watch requests in the helper tab
4. Files appear organized by table type (similar to Studio layout)

Large applications are loaded completely: every table is paged past the Table API limits, and the completion message tells you how many records and tables were loaded. AI agents get the same in one call through the `pull_scope` Agent API command (`snu pull-scope <scope>` from the CLI); see [AI Agent Support](https://snutils.com/docs/guide/scriptsync/ai-agent-support).

### Context Menu and Command Palette

Most options are available via context menu or command palette:

## Context Menu Visibility

The sn-scriptsync context menu commands only appear when the server is running. You can also hide them completely using the `showContextMenu` setting, with optional per-language overrides:

```
{
    "sn-scriptsync.showContextMenu": true,
    "[markdown]": {
        "sn-scriptsync.showContextMenu": false
    }
}
```

## Connection Troubleshooting

**"Upgrade Required" at `http://localhost:1978/` is expected.** ScriptSync uses that port for a WebSocket connection, not a web page. This response does not mean you need a paid upgrade or that a save failed. Check the connection and Activity log in the ScriptSync helper tab instead.

**`ERR_CONNECTION_REFUSED` means the helper could not reach the local ScriptSync server.** Open VS Code and check that sn-scriptsync is running in the status bar. Keep the helper tab open and verify that it reconnects. A refused connection while VS Code is stopped does not establish a problem with your ServiceNow instance.

**Changes only appear in Pending Saves?** Check Which Saves Sync. External file changes from Copilot or another agent are reviewed manually by default; [AI Agent Support](https://snutils.com/docs/guide/scriptsync/ai-agent-support#how-it-works) explains the optional auto-sync delay. Changing that delay does not make every kind of VS Code save sync automatically.

- **Widget HTML corrupted or script tags escaped?** If `template.html` changes `<script` to `&lt;script` only when syncing, see [Script Tags Escaped When Saving Widget HTML](https://snutils.com/docs/guide/scriptsync/widgets#script-tags-escaped-when-saving-widget-html).

## ScriptSync Does Not Connect in Brave

If ScriptSync fails in Brave but the same steps work in Chrome or Edge, inspect Brave's **Shields panel for the affected instance** and note blocked requests alongside errors in the ScriptSync helper tab. Shields can block site functionality; [Brave documents how to inspect site-specific controls](https://support.brave.app/hc/en-us/articles/360023646212-How-do-I-configure-global-and-site-specific-Shields-settings).

Ask your browser administrator to review any relevant block under your organization's policy. A browser-specific failure alone does not prove Shields is the cause. Include the comparison browser, helper connection state and exact error in your [support report](https://snutils.com/docs/troubleshooting/before-reporting-a-bug); do not disable protections globally as a troubleshooting shortcut.

## User Not Authenticated in Safari

If a ScriptSync request returns **"User Not Authenticated"**, first confirm you are signed in to the same ServiceNow instance in Safari. For an expired session, run `/token` on that instance and retry the held save from **Pending Saves**. See Confirmed Saves for the session refresh behavior.

If the error occurs only in Safari, compare the same operation in Chrome or Edge and record the browser versions, failed request status and helper tab error for [support](https://snutils.com/docs/troubleshooting/before-reporting-a-bug). The error alone does not identify a privacy setting to change. Apple's [Safari privacy settings](https://support.apple.com/guide/safari/sfri35610/mac) do not include a setting named "User Not Authenticated".

## Additional Resources

- [sn-scriptsync on GitHub](https://github.com/arnoudkooi/sn-scriptsync) — Source, changelog, and issue tracker
- [YouTube tutorials](https://www.youtube.com/results?search_query=sn-scriptsync+arnoudkooi) — Video walkthroughs and demos
