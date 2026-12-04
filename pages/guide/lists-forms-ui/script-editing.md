---
title: "Script Editing & Recovery"
description: "Recover unsaved script changes, open the full-screen editor, and look up properties and messages."
source: "https://snutils.com/docs/guide/lists-forms-ui/script-editing"
section: "guide"
last_updated: "December 3, 2026"
---

# Script Editing & Recovery

> Recover unsaved script changes, open the full-screen editor, and look up properties and messages.

[Forms overview](https://snutils.com/docs/guide/lists-forms-ui/forms)

## Script Recovery

SN Utils automatically backs up unsaved changes in script fields to the browser's session storage. Within the same tab, these backups can help you recover after a session timeout or navigation away from the record.

**How it works:**

- Every script field on a form is monitored for changes. When you edit code, SN Utils saves a local backup after a short debounce (3 seconds of inactivity).
- Backups are kept separately for each record and script field, so multi-field records (e.g. a Business Rule with both *Script* and *Condition*) are handled correctly.
- When you reopen the record, SN Utils compares the server version with the local backup. If they differ, a yellow recovery icon appears next to the field label.

**Recovering a script:**

1. Click the recovery icon to open a side-by-side diff view showing the current server version (left) and your backed-up version (right).
2. Review the differences, then choose:
  - **Apply Backup**: replaces the editor content with your backup so you can save normally
  - **Discard**: permanently removes the backup
  - **Close**: dismisses the dialog without changes; the icon remains for later

The backup is automatically cleaned up when the editor content matches the saved version (i.e. after a successful save).

> **Default**
>
> Backups are short-lived and stored only in the browser's session storage: they are **not** sent to any server or stored by SN Utils. Closing the tab clears its session storage. Do not rely on these backups after closing a tab or a browser crash. Within the same tab, backups persist across page navigations and session timeouts.

**Settings:** Script Recovery is enabled by default. It can be toggled via the `scriptrecovery` setting.

## Full Screen Monaco Editor

When "Enable Code Editor buttons" is enabled, you can open a full-screen editor for code fields.

## Script Editor Hover Lookups

In ServiceNow's native Monaco script editors, including Background Scripts, hover a `gs.getProperty('name')` call to see the property's value, type and description, with a link to the System Property record. Hover a `gs.getMessage('key')` or `gs.getMessageS('key')` call to see the message in every language it exists in, with a link to the Messages list filtered on that key. If nothing matches, the pop-up links to a filtered search so you can create the record.

Scripts from NOW SDK applications load their code from EcmaScript Module records (`sys_module`), for example `require('./dist/modules/server/AgentPreviewGenerator.js')` in a Script Include. SN Utils underlines these paths in `require()`, `import ... from` and `import()` calls. Cmd+click (Ctrl+click on Windows and Linux) a path to open its module in a new tab, or hover it to see the module's full path, exported names, application, size and last update, with its name as a link to the record. The module is looked up only when you hover or click. In a Script Include, Business Rule or other script, the path is matched against the modules of the record's own application. On a module record, relative imports such as `'../constants.js'` resolve against that module's own path, so you can follow imports from module to module. If an application has several versions installed, the pop-up lists each matching module. Platform packages such as `@servicenow/glide` have no record, and the pop-up says so.

## Version Tools

See [Version Tools](https://snutils.com/docs/guide/lists-forms-ui/version-tools) for version history, the Versions modal, script comparisons, changed-field sorting, and field-level change percentages.
