---
title: "Form Enhancements"
description: "ServiceNow form shortcuts and navigation, with guides to pasting files, attachment previews, record inspection, and script editing."
source: "https://snutils.com/docs/guide/lists-forms-ui/forms"
section: "guide"
last_updated: "December 15, 2026"
---

# Form Enhancements

> ServiceNow form shortcuts and navigation, with guides to pasting files, attachment previews, record inspection, and script editing.

Use SN Utils to navigate, inspect, and edit ServiceNow forms. Start with the everyday shortcuts below, or open the guide for your task.

| I want to… | Guide |
|---|---|
| Paste a screenshot or files onto a record | [Paste Screenshots & Files](https://snutils.com/docs/guide/lists-forms-ui/paste-screenshots-files) |
| Preview, download, or organize attachments | [Attachment Preview](https://snutils.com/docs/guide/lists-forms-ui/attachment-preview) |
| See who changed a record, inspect its data, or edit a field | [Record Inspection & Field Editing](https://snutils.com/docs/guide/lists-forms-ui/record-inspection) |
| Recover script changes or use the code editor | [Script Editing & Recovery](https://snutils.com/docs/guide/lists-forms-ui/script-editing) |
| Inspect version history, compare scripts, or see field-level change percentages | [Version Tools](https://snutils.com/docs/guide/lists-forms-ui/version-tools) |
| Understand field names, types, and dictionary actions | [Technical Names](https://snutils.com/docs/guide/lists-forms-ui/technical-names) |

> **Default**
>
> When CTRL is mentioned in shortcuts, use CMD on Mac.

## Record Tab Titles

Open `/manage` and turn on **Settings → Enduser Preferences → Record Tab Titles**. Reload open ServiceNow tabs. A saved classic form with both fields available shows a title such as `CHG0034567 - Update network infrastructure`. This also works when the classic form opens inside Next Experience or Lux.

The title reflects the form when it loads. Save and reload to see an edited short description. The setting is off by default because descriptions can appear in browser history and screen shares.

## Build List Filter from Form

CTRL-Click on field labels to build a list filter using current values.

Click on multiple labels (like Category, Assignment Group, Subcategory) to build a filter with those conditions. Clicking the generated link opens the filtered list in a new tab with the filter pinned.

CTRL-Click in the gray header bar to create a filter for the current record's Sys ID - a quick way to open the record in list view.

> **Default**
>
> **Bonus tip:** double-click in the header bar to quickly reload the form.

## Open a Referenced Record in a New Tab

Clicking the (i) preview icon next to a reference field loads a preview of that record, which can take a while on heavy records. To skip the preview and go straight to the record in a new tab:

- **CTRL-Click the (i) icon.** The record opens in a new tab and the preview is never loaded. On a Mac, CMD-Click is ServiceNow's own behavior. From 10.3.3.5, SN Utils adds CTRL-Click on Windows and Linux.
- **Double-click the (i) icon.** This also opens the record in a new tab, but the first click may start loading the preview behind it. It works for reference variables on catalog items and for Document ID fields too.

## Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| CTRL-S | Save the record |
| CTRL-SHIFT-S | Insert and stay (when supported) |
| CTRL-] | Next record (when available) |
| CTRL-[ | Previous record (when available) |
| CTRL-V | [Paste a PNG screenshot (free) or files from Finder/Explorer (Pro)](https://snutils.com/docs/guide/lists-forms-ui/paste-screenshots-files) |

## Disable Form Autofocus

ServiceNow automatically focuses the first editable field when a form loads. If that interferes with your hotkey workflow (e.g. you press `/` to trigger the slash popup and the keystroke lands in the form field instead), or if it scrolls long forms unexpectedly, you can switch the behaviour off.

Open the [Manage page](https://snutils.com/docs/guide/getting-started/basic-settings) → **Enduser Preferences** → toggle **Disable Form Autofocus**. SN Utils then quietly blurs the auto-focused field shortly after the form renders. As soon as you click or type, your interaction takes priority. The toggle only suppresses the initial autofocus.
