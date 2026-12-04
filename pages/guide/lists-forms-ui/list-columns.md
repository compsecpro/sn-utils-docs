---
title: "List Columns & Layouts"
description: "Add common and dot-walked fields to ServiceNow lists and share column layouts with portable URLs."
source: "https://snutils.com/docs/guide/lists-forms-ui/list-columns"
section: "guide"
last_updated: "November 2, 2026"
---

# List Columns & Layouts

> Add common and dot-walked fields to ServiceNow lists and share column layouts with portable URLs.

Choose the fields you need in a list, then reuse or share the layout. For field menus outside the columns dialog, see [Technical Names](https://snutils.com/docs/guide/lists-forms-ui/technical-names).

## Quick Add Fields

As an admin or developer, you often need to see who created or edited records and when. These fields aren't always on default lists.

Click the insert button added by SN Utils to quickly add common fields like Created, Updated, Created by, Updated by, and Scope.

The fields to add are configurable in the Settings tab of the [Manage page](https://snutils.com/docs/guide/getting-started/basic-settings).

> **Default**
>
> CTRL-Click on the icon to add the Sys ID column as the first column.

## Technical Names - Advanced Features

In the personalize list columns modal (click the cog icon), Technical Names unlocks additional features:

1. Trigger `/tn` to make the popup larger
2. Filter shown when there are 20+ options
3. Add dot-walked fields by clicking a field on the right, then typing the path (e.g., `caller_id.manager`) and pressing Enter
4. Quick link to add the Sys ID column

Clicking a field on the right prefills the dot-walk box with `field.` and leaves the cursor in the list, so pressing a letter still jumps to a column. Press `.` with a field selected to move straight into the box and continue the path.

### Browse Dotwalked Fields Pro

Next to the dot-walk box is a **Browse dotwalked fields** button that opens a field browser for the current table. Click a field to add it as a column, and click it again to take it back out; a tick marks everything that is already selected. Use the `›` on a reference field to step into the table it points at, up to four levels deep, so a path like `caller_id.location.country` can be assembled without typing it. Drag the browser by its header to move it out of the way, and it stays where you put it as you drill deeper.

Removing a plain field puts it back in the available list on the left. A dot-walked path is simply dropped, since it was never in that list to begin with.

Without Pro or an active trial the button is still there, dimmed, and clicking it offers the trial. The manual dot-walk box, the field filter and the Sys ID link above it are free.

### Adding Child Table Columns with ref_

When working with parent tables (like `task`), you can add columns from child tables using the `ref_` prefix. This lets you display child-specific fields on a parent table list without switching tables.

**Syntax:** `ref_<child_table>.<field_name>`

**Examples on the Task table:**

| Column Path | Shows |
|---|---|
| `ref_incident.caller_id` | Incident Caller |
| `ref_incident.resolved_at` | Incident Resolved date |
| `ref_change_request.risk` | Change Request Risk level |
| `ref_sc_request.requested_for` | Request - Requested For |

To add these columns:

1. Open the personalize columns modal (cog icon)
2. Enable Technical Names (`/tn`)
3. In the dot-walk field, type the `ref_` path (e.g., `ref_incident.caller_id`)
4. Press Enter to add the column

This is particularly useful for building unified dashboards across task types or creating reports that span multiple child tables.

> **Default**
>
> With great power comes great responsibility. Don't go overboard with multi-level dot-walk fields!

## Shareable List Column URLs

> **Note**
>
> This is a Pro feature.

Share your list column layout with other SN Utils users via a portable URL. This makes it easy to standardize list views across your team or carry column layouts between instances.

### Copy a List Column URL

1. Open the personalize columns modal (cog icon) on any list
2. Arrange the columns in the right slushbucket as desired
3. Click the **[SN Utils] Copy Personalize List URL** link added by SN Utils below the selected fields

SN Utils reads the selected columns and the current view, then copies a portable URL to your clipboard. The `snuparm_fields` value preserves the **order** of fields as they appear in the selected-columns list (top to bottom), including on Washington / newer personalize dialogs that use a different control id than classic `#slush_right`.

```
/incident_list.do?snuparm_fields=number,short_description,priority,assigned_to,state&sysparm_view=default
```

The URL is relative (no hostname), so it works on any ServiceNow instance with the same table. Click **(include instance URL)** to copy the full URL including the instance hostname.

### Apply Columns from a URL

When you open a list URL that contains `snuparm_fields`, SN Utils shows a confirmation modal with a side-by-side diff of your current columns vs. the proposed columns. Removed fields are highlighted in red, added fields in green.

- Click **Apply Columns** to set the new column layout on your list
- Click **Cancel** to keep your current columns

If the columns in the URL already match your current list, no modal is shown. The `snuparm_fields` parameter is automatically removed from the URL after you make your choice.

### Use in Slash Commands

You can use `snuparm_fields` URLs as custom slash commands. Create a custom command in [Manage Settings](https://snutils.com/docs/guide/slash-commands/custom-commands) with a URL like:

```
incident_list.do?sysparm_query=active=true^priority=1&snuparm_fields=number,short_description,caller_id,assigned_to,state
```

This combines a filter with a column layout in a single command. When the column confirmation modal appears, click Apply to set the columns.
