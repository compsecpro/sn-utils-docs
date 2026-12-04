---
title: "List Enhancements"
description: "SN Utils features for ServiceNow lists including encoded query editing, quick add fields, copy cells, technical names, and shareable list column URLs."
source: "https://snutils.com/docs/guide/lists-forms-ui/lists"
section: "guide"
last_updated: "November 2, 2026"
---

# List Enhancements

> SN Utils features for ServiceNow lists including encoded query editing, quick add fields, copy cells, technical names, and shareable list column URLs.

Most features for lists also work on related lists and embedded lists on forms.

You can navigate to any table list using slash commands. For example, use `/incident` to navigate to the incident table (trigger slash commands with CTRL-/, ALT-/, or CMD-/).

> **Note**
>
> Some examples on this page use demo data that is available on a ServiceNow Personal Developer Instance (PDI). If a query doesn't return results on your instance, you may need to adjust it for your data.

## Choose a List Task

| Task | Guide |
|---|---|
| Edit encoded queries or build complex conditions | [List Filters & Encoded Queries](https://snutils.com/docs/guide/lists-forms-ui/list-filters) |
| Copy cells, columns, or complete long values | [Copy & Edit List Data](https://snutils.com/docs/guide/lists-forms-ui/copy-list-data) |
| Add fields, browse dot-walks, or share column layouts | [List Columns & Layouts](https://snutils.com/docs/guide/lists-forms-ui/list-columns) |
| Inspect field names and use field actions | [Technical Names](https://snutils.com/docs/guide/lists-forms-ui/technical-names) |

## Switch to Application Scope from a List

Right-click a cell that links to an application, like the Application column on Update Sets or Customer Updates, and the list context menu gets a **Switch to Application Scope** entry.

Selecting it sets your current application to that scope and reloads the page, saving the round trip through the application picker. It works on any list cell that links to an application record, including the name column on the Applications list itself, in classic lists (UI16 and the Polaris backstage). As with the picker, switching scope requires a role that is allowed to change the current application.

This entry is a built-in [Command Automation](https://snutils.com/docs/guide/slash-commands/command-automations) that is on by default: you can scope it to specific instances or switch it off under **Settings → Commands → Automations**, and with Pro you can add your own right-click menu actions the same way.

## Linkify Lists

In tables like `sys_update_xml`, SN Utils generates clickable links to target records from the list.

The name column becomes clickable (except for deleted records). This lets you navigate directly to the target record without opening the update record first.

Similar linking happens in log messages - when a `table.sys_id` pattern is found, it creates a link to that record. Try `/log .script` to see examples.

## Technical Names Basics

Technical Names is one of the most popular features. Toggle it using:

- Slash command `/tn`
- Double-click whitespace below the list
- Checkbox in the Settings tab
- Extension shortcut (default CTRL/CMD-2)
- InstanceTag play button click

When enabled:

1. Table name appears next to the Table label
2. Field names appear next to Field labels (easy to identify dot-walked fields)
3. Same for field names in list columns

Run `/tn` again to toggle off.
