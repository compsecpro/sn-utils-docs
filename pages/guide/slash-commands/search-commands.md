---
title: "Search Commands"
description: "Find ServiceNow records by sys_id or number, search navigation menus, and open specialized searches."
source: "https://snutils.com/docs/guide/slash-commands/search-commands"
section: "guide"
last_updated: "November 23, 2026"
---

# Search Commands

> Find ServiceNow records by sys_id or number, search navigation menus, and open specialized searches.

Beyond table searches, SN Utils provides specialized search commands.

## Choose a Search

| Find | Command or guide |
|---|---|
| A record when you only know its sys_id | Sys ID Search |
| Text in scripts and configuration fields | [Code Search](https://snutils.com/docs/guide/slash-commands/code-search) |
| Tables and fields included in GraphQL search | [Code Search Configuration](https://snutils.com/docs/guide/slash-commands/code-search-configuration) |
| A menu item or module | Unified Menu Search |
| A record by number | Global Search |
| A portal widget or UI Builder experience | Custom Searches |

## Sys ID Search

Often you have a Sys ID but don't know the table. This command finds it:

`/b9377c460b0131109dae8a8db777b295`

The search is optimized to start with common base tables (sys_metadata, users, task) for faster results.

**Usage options:**

- `/<sys_id>` - Direct sys_id
- `/sysid <sys_id>` - Explicit command
- `/"sys_id"` - Sys ID in quotes

> **Default**
>
> You can insert selected text by pressing `\`. Select a sys_id on the page and press `\` to paste it into the slash command.

This command requires admin role.

## Unified Menu Search

When slash commands find 3 or fewer matches, it searches the unified navigation (all Next Experience menus).

SN Utils searches the entire menu hierarchy, and word order doesn't matter.

The search also matches against target URLs:

> **Default**
>
> Press SHIFT to toggle keyboard navigation for the first ten results. The numbers beside the results tell you the current state: green means the digit opens that result, grey means it types into the search box.
>
> You can also use the arrow keys in any numbered result list: Down moves into the list, Up and Down move between results, and Enter opens the highlighted one. Up from the first result returns to the search box, where Up keeps browsing your command history.

## Global Search

When no specific command matches, pressing Enter performs an instance search:

## Custom Searches

Some commands search specific types and open results directly:

| Command | Action |
|---|---|
| `/spw` | Search portal widgets, open in widget editor |
| `/uibe` | Search UI Builder Experiences, open in UI Builder |
| `/luxe` | Search [Lux](https://snutils.com/docs/guide/lists-forms-ui/lux) experiences, open the experience |
| `/luxw` | Search Lux widgets, open the widget record |

You can create your own custom search commands - see [Custom Commands](https://snutils.com/docs/guide/slash-commands/custom-commands).
