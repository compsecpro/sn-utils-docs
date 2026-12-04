---
title: "Record Inspection & Field Editing"
description: "Inspect record metadata and values, find any table field by name or label, edit fields, use technical names, and navigate scope and table tools."
source: "https://snutils.com/docs/guide/lists-forms-ui/record-inspection"
section: "guide"
last_updated: "November 23, 2026"
---

# Record Inspection & Field Editing

> Inspect record metadata and values, find any table field by name or label, edit fields, use technical names, and navigate scope and table tools.

[Forms overview](https://snutils.com/docs/guide/lists-forms-ui/forms)

## Who Edited This

Click the question mark icon (added by SN Utils) in the form header to see record metadata. The page scrolls to the top automatically when the panel opens so it's always in view, even on long, scrolled-down forms.

Shows:

1. Table and Sys ID
2. Created/Updated information, update count, and scope (for metadata)
3. Action pills: *Show in list* (filtered to this record), *View data* / *View data (popup)*, *Table Fields* (opens the Table Fields panel for this table's inheritance chain with on-form status), *Technical Names* toggle, *Form Analyzer* (Pro), and *Record Atlas* (Pro: opens the record as a [live ERD](https://snutils.com/docs/guide/lists-forms-ui/record-atlas))

## View Data

View Data is a supercharged Show XML. Access it via:

- Slash command `/vd`
- Double-click on the question mark icon
- View Data tab in the popup

Features:

1. Basic record information and link
2. Search field
3. Option to hide empty rows
4. Additional info like field name and display value
5. Copy button for exporting to Excel
6. **Record Atlas** (Pro): opens the record as a [live ERD](https://snutils.com/docs/guide/lists-forms-ui/record-atlas) you can follow reference by reference

## Table Fields

Table Fields lists every field of the table and its parent tables in a panel above the form, including fields that are not on the form. Open it with:

- The **Table Fields** pill in *Who edited this*
- **Show Table Fields** in the [table name pill](https://snutils.com/docs/guide/lists-forms-ui/technical-names#table-name-pill)

Features:

1. Fields grouped by table inheritance, each marked visible, hidden, or off the form
2. The saved value under every field on a saved record, in its own box
3. **Name / Label / Both** switch for what the rows and table names show (Both by default)
4. Filter that matches column names and labels
5. Edit any field in place, on the form or not, including fields that are read-only in the dictionary (Pro, admin role)
6. View and copy the full value of any field you cannot edit

Table Fields is a [preview feature](https://snutils.com/docs/getting-started/preview-features): free on every plan for now, and part of Pro later. See [Table Fields Panel](https://snutils.com/docs/guide/lists-forms-ui/technical-names#table-fields-panel) for the details.

## Double-Click to Edit Value

Double-click a field label to open the Field Editor popup showing the field name, table, and type.

For choice fields, you can toggle between a select dropdown and a raw text input using the toggle button. This lets you either pick from available choices or type a value directly. The editor also provides Copy and Dictionary buttons for quick access to the value and the dictionary entry.

This works for read-only fields too (admin only). Try changing a reference field to a Sys ID value.

> **Default**
>
> SN Utils always operates with the logged-in user's permissions. Server-side checks (ACLs, Data Policies) cannot be overridden. Some features require Admin role or are blocked for non-admin users.

## Technical Names on Forms

Like lists, Technical Names adds valuable information to forms:

1. Field technical names shown next to labels (easy to identify dot-walked and cross-scope fields)
2. Choice values displayed after choice labels
3. View name at top (if not default view)
4. Click the field-type icon that appears when hovering over a technical name pill to see the full `table.field` path, field type, and quick actions like Open Dictionary, Copy field name, Copy table.field, and Edit Field

List field values (like Watch List) are converted to hyperlinks to the underlying records, with a red X to remove values.

### Advanced Features

Depending on field type, labels become hyperlinks:

- Reference fields link to the underlying record
- Translatable fields link to translations
- The ? behind UI actions links to the UI Action record

Header bar additions: Open the [table name pill](https://snutils.com/docs/guide/lists-forms-ui/technical-names#table-name-pill) for **Show Scratchpad** and **Show Table Fields**. These open themed panels above the form; see Table Fields.

Use **Toggle label** to change the label display. The [Technical Names guide](https://snutils.com/docs/guide/lists-forms-ui/technical-names) covers the field-type icons, popovers, and table actions in detail.

For related lists, normal lists show the table name, while scripted relations show a link to the `sys_relationship` record.

## Switch Scope

When viewing a metadata record in a different scope, click to switch scope with one click instead of making one-off edits.

## Table-Specific Additions

Some enhancements only apply to specific tables:

- **Tables (sys_db_object)** - Link to open the collection dictionary entry
- **PA Formula Indicators (pa_indicators)** - Clickable links to indicators used in the formula
