---
title: "Other UI Enhancements"
description: "SN Utils features for Next Experience, Workspaces, Background Scripts, Studio, and Service Portals."
source: "https://snutils.com/docs/guide/lists-forms-ui/other-uis"
section: "guide"
last_updated: "December 7, 2026"
---

# Other UI Enhancements

> SN Utils features for Next Experience, Workspaces, Background Scripts, Studio, and Service Portals.

Besides Lists and Forms, SN Utils enhances several other ServiceNow interfaces.

## Next Experience Header

SN Utils can add pickers in the header (like in UI16) without taking extra screen space.

**Features:**

- Application and Update Set pickers in the header
- Icon next to the Update Set picker opens the [Update Set Manager](https://snutils.com/docs/guide/lists-forms-ui/update-set-manager) (`/usm`)
- Double-click a group (All or Favorites) to pin it
- Immediate sync of changes to other tabs in the same session

**Configuration:**

- Enable via: *Show (Next UI) or Enhance (UI16) Application and Update Set picker at page load*
- Pickers hide when clicking the search icon
- Domain and encryption context pickers added for applicable instances
- Items are clickable and open underlying searches
- CTRL-Click / CMD-Click to activate matching slash command
- Optional warning when default update set is active
- **Hide on a single instance:** hover the pickers and click the small × that appears, or run `/hpt`, to silence the header pickers on *this* instance only — the global setting stays on for every other instance. Use `/hpt` again to turn them back on.
- **In the Lux shell**, the scope and update set appear in a pill next to the sidebar. See [SN Utils Header and Picker Pill](https://snutils.com/docs/guide/lists-forms-ui/sn-utils-header).

### The SN Utils Header

Your instance and a **Tools** menu at the right of this header, chosen per instance from the SN Utils popup or with `/htt` (Pro). Popped-out forms and lists can get a full-width header or a scope and update set pill. See [SN Utils Header and Picker Pill](https://snutils.com/docs/guide/lists-forms-ui/sn-utils-header).

## Next Experience Workspaces

Workspace enhancements are growing. Currently available:

### Lists in Workspaces

With Technical Names activated:

1. Filter added to the list overview
2. Names shown behind labels
3. Icon to view/modify the encoded query
4. Link to open the same table in classic list view
5. Table name displayed

### Forms in Workspaces

1. Link with table name and view - opens form in classic UI
2. Small link to refresh the form
3. Button to dump variables to console and instantiate `g_form` for debugging

> **Default**
>
> In Next Experience, everything loads asynchronously. For this reason, Technical Names activation doesn't work automatically in Workspaces - you need to toggle it manually.

### Fill test data in Workspace (Pro)

Run `/rnd` on an active Configurable Workspace record to fill empty mandatory fields with test data. Use `/rnd -a` for all empty editable fields. Existing values, hidden fields and read-only fields are preserved. Requires admin access or impersonation.

The command follows the active record when you switch Workspace tabs. If you switch forms while filling is still running, pending writes stop. References use the form's own lookup and its qualifiers. Review the values before saving: `/rnd` does not save or submit the record.

**Plan availability:** Workspace filling requires Pro, Enterprise or an active Pro trial. `/rnd` in UI16 and Service Portal remains available on Free.

With an updated ScriptSync agent, use `run_slash_command` with `/rnd` or `/rnd -a`. The response reports completion, cancellation or an error, plus filled and skipped field counts. A Workspace request without Pro access returns `E_PRO_REQUIRED` before any fields are filled.

## Background Script

SN Utils enhances the Background Script page with a Monaco code editor. Since Washington, this is also available out-of-box, but SN Utils adds improvements.

Enable **Better BG Script** under **Manage → Settings → Developer Tooling**. Turn it off to use the instance's editor without these SN Utils enhancements.

**Enhancements:**

1. Draggable split screen - results display on the same page
2. Enhanced right pane with buttons to toggle output — output detects sys_ids and offers a confirm popup with *Search /sysid* and *Copy sys_id* on click, plus *Open record* when the sys_id is prefixed by a table (e.g. `incident.abc…`). Cmd/Ctrl-click skips the popup.
3. Tabs to quickly select earlier scripts you've run and review the impacted records
4. Execute with CTRL-Enter (CMD-Enter on Mac) and Context menu to toggle options or trigger searches
5. Title shows script state: ⚪ Waiting, 🔴 Running, 🟢 Finished
6. Added margin to the page
7. URL parameter `content` prefills the script (used by `/bgc` and `/bgl` commands)

Need to run a script in a scope this page does not list, such as a store app? Open the [Script Runner](https://snutils.com/docs/guide/slash-commands/script-runner) with `/bgx`: the same background script, hosted by SN Utils, with every application scope in the picker.

## Studio

The classic Studio (open via `/st`) doesn't have built-in search for metadata in your scope. SN Utils adds it!

## Service Portals

SN Utils adds features to Service Portals as well.

After triggering `/tn` (Technical Names), variable names appear behind labels - useful for identifying variables on catalog items and other portal pages.

The `/rnd -a` command attempts to fill empty editable variables with random values, making it easier to test forms. Service Portal filling remains available on Free:

- Without `-a` flag, only mandatory fields get filled
- If there are dependencies, the command reruns to fill all fields
- Reference variables stay inside their reference qualifier, so a variable restricted to certain choices only gets one of those choices
- Qualifiers that depend on the values already on the form are resolved through the variable's own reference lookup, the same one the picker uses, so they get filled too
- The log distinguishes **FILLED** (a value inside the qualifier was picked), **EMPTY** (the qualifier is valid but nothing matches, often because of the parent value chosen a moment earlier) and **SKIPPED** (the qualifier could not be resolved at all)

The log reports every field it touched. Press Escape once and it stays on screen as a small card so you can read it while checking the form, with a **Copy** button for pasting it into a ticket. Press Escape again, or click **Close**, to dismiss it. The same log is also written to the browser console.

This works great for testing catalog items and forms quickly.
