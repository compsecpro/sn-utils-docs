---
title: "Utility Commands"
description: "SN Utils utility slash commands for switching scope, impersonating, elevating roles, and other common tasks."
source: "https://snutils.com/docs/guide/slash-commands/utility-commands"
section: "guide"
last_updated: "December 10, 2026"
---

# Utility Commands

> SN Utils utility slash commands for switching scope, impersonating, elevating roles, and other common tasks.

Beyond navigation and search, slash commands provide utility functions for common administrative tasks.

## Switch Application (/sa)

Switch application scope quickly:

- Without argument: Shows last 10 scopes you've used
- With argument: Searches scope name and ID

Navigate by typing the number (press SHIFT first if numbers are inactive).

### Related Switch Commands

| Command | Action |
|---|---|
| `/su` | Switch Update Set (searches update sets in current scope) |
| `/usm` | Open the [Update Set Manager](https://snutils.com/docs/guide/lists-forms-ui/update-set-manager) dialog (browse and manage across scopes) |
| `/usd` | Switch to the Default update set of your current application scope, without opening the manager |
| `/us` | Open the Update Sets list, filtered on name. Takes switches, so `-n` opens a new update set form |
| `/sd` | Switch Domain (domain-separated instances only) |

## Impersonate (/imp, /unimp)

Impersonate a user:

- Without argument: Shows recent impersonations. Press a number to impersonate that user.
- With argument: Searches by username. When the search finds exactly one user, press Enter again to impersonate them.

Use the arrow keys to pick from a longer list: Down moves into the results and Enter impersonates the highlighted user.

While impersonating, use `/imp` again or `/unimp` to stop impersonation.

### Impersonate a group manager or member (/impm, /impg)

Find the right test user by starting from a group instead of a name:

- `/impm <group>`: searches active groups by name and impersonates the group's manager directly.
- `/impg <group>`: searches active groups by name, lists the active members of the selected group, and impersonates the member you pick.

Both commands only consider active groups and active users, so you land on an account that can actually log in.

## Elevate Role (/elev)

Toggle elevated roles:

- `/elev` - Toggle security_admin role
- `/elev <role>` - Toggle a specific elevated role

The page reloads after execution.

## Switch Language (/lang)

Switch session language with a 2-letter code:

`/lang nl` - Switch to Dutch

If the language isn't installed on the instance, nothing changes.

## New Tabs (/tab, /env)

Open new tabs:

| Command | Action |
|---|---|
| `/tab` | Open new tab of current instance |
| `/tab esc` | Open Employee Center Portal |
| `/env` | Show known instances to open the current page in |
| `/env <instance>` | Open current URL in different instance |
| `/env -col <instance>` | Open the current list on another instance with your current columns (Pro) |

You can pass either a full hostname (`/env myinstance.servicenowservices.com`) or just the instance name (`/env myinstance`). A short name is first matched against your known instances, then against the domain of the instance you are on, so it also works for instances on a custom domain such as `.servicenowservices.com`. If nothing matches, `.service-now.com` is assumed. The same resolution applies to `/diffenv`.

> **Default**
>
> For an instance you switch to often, you can also create a custom nested command, for example `//env myinstance.example.com` named `envprod` - see [Nested Commands](https://snutils.com/docs/guide/slash-commands/custom-commands#nested-commands).

### Instance picker

When you run `/env` without an argument, SN Utils shows a numbered list of all your known instances sorted by most recently visited. Each entry shows the instance tag name and hostname. Click an instance or press its number to open the current page there.

The list is built from every instance you have visited. If you have configured an instance tag, its label and color are shown for easy identification.

### Match columns across instances (Pro)

> **Note**
>
> **Pro feature.** Add the `-col` switch when running `/env` from a list to carry your **current column layout** over to the target instance — ideal for comparing the same list side by side on two environments.

Run `/env -col <instance>` to open the current list on another instance with the exact set of columns (and view) you have on screen. Use `/env -col` on its own to pick the target from the instance picker instead. On arrival, SN Utils asks to apply the columns, then persists them as your personalized list layout on that instance — the same mechanism as **Copy Personalize List URL**. The switch has no effect on pages that aren't lists.

## Pop In or Out (/pop)

Toggle a page between **framed** (inside ServiceNow navigation) and **frameless** (standalone, no navigation chrome) mode.

### How it works

ServiceNow wraps pages inside a navigation frame using URLs like `nav_to.do?uri=…` (Classic UI) or `now/nav/ui/classic/params/target/…` (Next Experience / Polaris). The `/pop` command toggles between these two states:

- **Pop out** — If the current page is inside the navigation frame, `/pop` extracts the inner URL and navigates directly to it, removing the top navigation bar, application navigator, and sidebar. This gives you a clean, full-width view of the page.
- **Pop in** — If the current page is already frameless (loaded directly without `nav_to.do`), `/pop` wraps the URL back inside the navigation frame so the standard ServiceNow navigation reappears.

### Keyboard shortcut

`/pop` can also run from a keyboard shortcut. It has no key by default; assign one to **Pop-In / Pop-Out** in your browser's extension shortcut settings.

### When to use it

- Quickly get a distraction-free view of a form or list without the sidebar navigation
- Toggle the navigation back when you need to switch modules
- Share a clean direct URL to a record without the navigation wrapper
- Works in both Classic UI and Next Experience / Polaris

> **Default**
>
> If you always want pages to load without the navigation frame, you can enable *Always show top navigation* in the SN Utils settings instead of toggling manually with `/pop`.

## Time-Based Filter Switches

When searching tables, you can use time-based switches to filter records by when they were created or updated. These work with any table command.

### Syntax

`-<type><number><unit>`

| Type | Meaning |
|---|---|
| `-u` | Updated in the last... |
| `-c` | Created in the last... |
| `-uc` | Updated or created in the last... |
| `-um` | Updated by me in the last... |

| Unit | Meaning |
|---|---|
| `s` | Seconds |
| `m` | Minutes |
| `h` | Hours |
| `d` | Days |
| `w` | Weeks |
| `M` | Months |
| `q` | Quarters |
| `y` | Years |

### Examples

| Command | Result |
|---|---|
| `/incident -u5d` | Incidents updated in the last 5 days |
| `/task -c3h` | Tasks created in the last 3 hours |
| `/incident -uc15m` | Incidents updated or created in the last 15 minutes |
| `/sys_script -um1w` | Script Includes updated by me in the last week |
| `/sys_update_xml -c1d` | Update XML records created in the last day |

These switches generate encoded query filters automatically and can be combined with other switches and search terms:

`/br myBusinessRule -u2d -s` — Business Rules matching "myBusinessRule", updated in the last 2 days, in the current scope.

## Random Values (/rnd)

Fill random values in fields for testing. Reference fields stay inside their reference qualifier, including qualifiers that depend on the values already on the form, which are resolved through the field's own reference lookup. See [Other UIs](https://snutils.com/docs/guide/lists-forms-ui/other-uis) for details on portal usage.

## Expand Messages & Filter Areas (/expand)

Enlarge the form message output area, the list filter condition builder, and multi-select filter boxes so everything is visible without scrolling in a 260px strip. Run it manually on any form or list — or let the **Expanded messages & filters** [Command Automation](https://snutils.com/docs/guide/slash-commands/command-automations) run it for you automatically.

## Clear Local Storage (/cls)

Clear the browser's local storage for the current instance. Useful when:

- Menu isn't updating
- New tables missing from table lists

Run `/cls` and reload the page.

## CSDM Overview & Lens (/csdm) Pro

Run `/csdm` on a CSDM or CMDB form to open the record Lens: identify its entity and domain, inspect important field and life-cycle evidence, and review relevant relationships. Run the same command from a page without a current record to open CSDM Overview with domain explanations, indicative instance signals, and deep links to key tables.

[Learn more about CSDM Lens →](https://snutils.com/docs/guide/csdm/csdm-lens)

## Back to Previous Tab (/back) Pro

Jump straight back to the ServiceNow browser tab you were on before this one — the tab marked **1️⃣** by [Tab Markers](https://snutils.com/docs/guide/lists-forms-ui/tab-markers). The trail is per browser window and only includes ServiceNow tabs.

## Diff Editor (/diff1, /diff2, /diffenv)

Compare two records:

1. Open first record, run `/diff1` (opens diff tab)
2. Open second record, run `/diff2`

The diff always uses the record shown on screen: when a Workspace or Next Experience page keeps an earlier form around after you navigate, the record is taken from the page address instead. Results go to the diff tab that `/diff1` opened, so older diff tabs are left alone.

In the diff tab, switch between **Side by Side** and **Inline**, and turn on **Wrap lines** to keep long script lines in view instead of scrolling sideways. The wrap choice is remembered.

When both records are a form layout, form section, list layout, related list, or choice list, the diff tab opens as a [Simplified Layout Diff](https://snutils.com/docs/guide/lists-forms-ui/version-tools#simplified-layout-diff): a table of the added, removed, moved, and modified items instead of XML. Run `/upgradediff` on an Upgrade Details, Version, or Customer Update record to compare its versions that way.

**Cross-instance comparison:** Use `/diffenv <instancename>` to compare the same record across instances (must be logged into both). Running `/diffenv` without an argument shows the same instance picker as `/env`, letting you pick the target instance from a list.

> **Default**
>
> For frequent cross-instance comparisons, create a custom nested command - see [Nested Commands](https://snutils.com/docs/guide/slash-commands/custom-commands#nested-commands).
