---
title: "Version Tools"
description: "Review version history with /versions, compare scripts, sort changed fields first, and see the percentage changed per field."
source: "https://snutils.com/docs/guide/lists-forms-ui/version-tools"
section: "guide"
last_updated: "November 12, 2026"
---

# Version Tools

> Review version history with /versions, compare scripts, sort changed fields first, and see the percentage changed per field.

Version Tools help you find an earlier version of a ServiceNow record and understand what changed. Open version history from a form, compare a script in the full-screen editor, or review fields on a ServiceNow Compare page.

Version history and the editor's version comparison are available in Free. The Compare page layout, changed-field sorting, and field-level change percentages are available with Pro and during an active trial.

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
- [Slash Command Cheat Sheet](https://snutils.com/docs/guide/slash-commands/cheatsheet#data-and-record-commands): `/versions`, `/diff1`, `/diff2`, and `/diffenv`.
