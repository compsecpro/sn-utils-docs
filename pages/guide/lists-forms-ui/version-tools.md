---
title: "Version Tools"
description: "Review version history with /versions, compare scripts, compare form and list layouts side by side, sort changed fields first, and see the percentage changed per field."
source: "https://snutils.com/docs/guide/lists-forms-ui/version-tools"
section: "guide"
last_updated: "December 15, 2026"
---

# Version Tools

> Review version history with /versions, compare scripts, compare form and list layouts side by side, sort changed fields first, and see the percentage changed per field.

Version Tools help you find an earlier version of a ServiceNow record and understand what changed. Open version history from a form, compare a script in the full-screen editor, or review fields on a ServiceNow Compare page.

Version history, the editor's version comparison, and the Simplified Layout Diff are available in Free. The Compare page layout, changed-field sorting, and field-level change percentages are available with Pro and during an active trial.

## Open Version History

On a saved configuration record, such as a Business Rule or Client Script, run `/versions` to open its captured versions, newest first. These are ServiceNow's update versions (`sys_update_version`), so the available history depends on what ServiceNow has recorded and what your account can read.

## Versions Modal

For metadata forms without the Versions related list, SN Utils adds a **[SN Utils] Versions** link with a version count. Click it to open the history in a modal without changing the form layout. Where the modal is unavailable, the link opens the Versions list in a new tab.

SN Utils adds this link in your browser. It does not create a ServiceNow UI Action or change the form's related-list configuration.

## Compare Scripts in the Code Editor

1. Open a script field in the [full-screen Monaco editor](https://snutils.com/docs/guide/lists-forms-ui/script-editing#full-screen-monaco-editor).
2. Select an earlier version from the **Compare** dropdown.
3. Review the side-by-side diff against the editor's current content. Version details identify the update set, date, and author where available, with links to the underlying records.
4. Select **Compare: --None--** to return to the normal editor.

Selecting a version opens a comparison; it does not save that version back to the record.

## Simplified Layout Diff

ServiceNow saves a form layout, form section, list layout, related list, or choice list as one block of XML. Its own comparison therefore shows two long XML values for these records, and you have to find the difference yourself. The Simplified Layout Diff reads both versions and puts the items side by side: which fields, columns, related lists, or choices were added, removed, moved, or modified, each with its position.

### Open It

- **Upgrade Details**: on a skipped form layout, form section, list layout, related list, or choice list, click **[SN Utils] Simplified Layout Diff** in the form header. It compares your current version with the incoming upgrade. For a Store app with only the incoming version saved, see **Current (Live)** below.
- **Compare to Current and other version Compare pages**: the same button sits beside **Revert to Selected Version**. It compares the versions the page shows, in the same left and right order.
- **A Version, Customer Update, or layout record**: run `/upgradediff`.
- **`/diff1` and `/diff2`, and Compare in the Activity Feed**: when both sides are a layout or choice list, the Diff Viewer opens in the simplified view on its own.

### Current (Live)

Some Store app upgrades save only the incoming version. When the live record is readable, SN Utils shows **Current (Live)** on the left and **Incoming Upgrade** on the right. This works for form sections, forms, lists, related lists and choice lists.

**Current (Live)** reflects the instance when you open the comparison. It can include changes made since the upgrade. If the live record cannot be read, SN Utils reports that the comparison is unavailable.

### Read the Comparison

- The **Status** column marks each item as **Added**, **Removed**, **Moved** (with the position it came from or went to), **Modified** (with the changed attributes), or **Unchanged**. The counts above the table give the totals.
- **Changes only** hides the unchanged items.
- **Original version** and **Modified version** let you choose from the available versions, for example the base system version beside an earlier update set.
- **Copy summary** copies the changes as a Markdown table, ready to paste into the comment or work notes of the upgrade record.
- **Raw XML** switches to the normal text comparison of the two XML values, and **Simplified Layout** switches back.

Choice lists are grouped per language.

Simplified Layout Diff reads saved versions and live records using your ServiceNow session. To revert, merge or resolve a change, use ServiceNow’s own actions on Upgrade Details or Compare.

## Changed Fields First Pro

On ServiceNow Compare pages, Pro puts changed fields at the top so you can review them without scrolling through unchanged values. A compact toolbar, readable field labels, and subtle highlighting help you scan the comparison.

The summary above the table counts the fields highlighted by ServiceNow when the comparison opens, including scripts, checkboxes, choices, and references. Clear **Changed fields first** to restore the original order. Field editors and merge controls stay attached to their fields.

### Percentage Changed per Field

Each text field with a **Compare** link shows its own change badge, for example **31% changed**. This measures the content of that field, not the percentage of fields changed on the record. Click **Compare** to inspect the text differences.

The percentage aligns unchanged characters and measures the changed content relative to the longer value. It ignores line-ending style and leading or trailing whitespace on each line. The badge updates as you edit or merge the field. Identical values show **0% changed**, and very small changes show **<1% changed**.

**Percentage unavailable** means the text is too large or the comparison exceeds the calculation budget. The budget keeps the page responsive; it is based on text size and comparison work, not a fixed number of lines. You can still use the **Compare** link to review the differences.

## Related Guides

- [Script Editing & Recovery](https://snutils.com/docs/guide/lists-forms-ui/script-editing): recover unsaved edits, use the full-screen editor, and look up properties and messages.
- [Forms](https://snutils.com/docs/guide/lists-forms-ui/forms): form shortcuts and navigation.
- [Slash Command Cheat Sheet](https://snutils.com/docs/guide/slash-commands/cheatsheet#data-and-record-commands): `/versions`, `/diff1`, `/diff2`, `/diffenv`, and `/upgradediff`.
