---
title: "Lux Experience"
description: "SN Utils in the ServiceNow Lux experience: slash commands inside the Lux shell, your scope and update set always in view, the Lux Inspector (/lux), and Lux widgets in Code Search."
source: "https://snutils.com/docs/guide/lists-forms-ui/lux"
section: "guide"
last_updated: "December 7, 2026"
---

# Lux Experience

> SN Utils in the ServiceNow Lux experience: slash commands inside the Lux shell, your scope and update set always in view, the Lux Inspector (/lux), and Lux widgets in Code Search.

Lux is the experience ServiceNow introduced with the Brazil release. Its navigation, home page and a growing number of applications are built from Lit web components and served under `/aiux/`. Classic forms and lists still exist: they open inside the Lux shell.

SN Utils works in both parts.

## Slash Commands in the Lux Shell

Open the slash command popup anywhere in the Lux shell, as you do in the classic UI.

- **The current record, table and list filter are found** when a classic form or list is open in the shell. Commands that act on them, such as `/list` or `/bgc`, work as they do in the classic UI.
- **Classic pages open inside the shell.** Type a table name or a command that opens a classic page and it loads in place. From a Lux page such as Home, it opens inside the shell in the same tab.
- **Cmd/Ctrl+Enter** still opens the result in a new tab.
- **`/pop`** takes a classic page out of the Lux shell, and puts it back.

## Scope and Update Set in the Lux Shell

The Lux shell keeps the application scope and update set behind the globe button in the sidebar footer. SN Utils shows them in a small pill next to the sidebar, so you can see where your changes go without opening the picker.

- **Click the scope** to switch application with `/sa`, or **click the update set** to switch with `/su`. On a domain-separated instance outside global, the domain appears too and opens `/sd`.
- **The stacked icon or Alt+click on the update set** opens the [Update Set Manager](https://snutils.com/docs/guide/lists-forms-ui/update-set-manager).
- **A Default update set is shown in red**, like the header pickers in Next Experience. You can turn this warning off in settings.
- **It stays current.** A switch in the native picker or in another tab shows up in the pill without a reload.
- **Tools** (Pro): the grid icon on the pill opens a short menu with the Update Set Manager (`/usm`), the Lux Inspector (`/lux`), Code Search (`/code`) and the Script Runner (`/bgx`).
- **Move it** by dragging the grip that appears on its left edge when you hover the pill. The place is remembered per instance; double-click the grip to put the pill back beside the sidebar.
- **Hide it on one instance** by hovering the pill and clicking the small ×, or with `/hpt`. Run `/hpt` again to bring it back.

The pill follows the **Header Pickers** setting and appears only when the Lux shell shows its own scope picker, so users without access to the picker do not see it.

### Show It as a Header at the Top

With Pro, the pill can become a full-width header above the Lux shell, with your Instance Tag and a Tools menu on the right. Hover the pill and click the bar icon, choose **Header** in the SN Utils popup, or run `/htt`. The shell gets shorter, so nothing is hidden behind it. See [SN Utils Header and Picker Pill](https://snutils.com/docs/guide/lists-forms-ui/sn-utils-header).

## Lux Inspector (/lux)

Type `/lux` on any page under `/aiux/` to see what the page is made of. The Lux Inspector opens on the right:

| Section | What it shows |
|---|---|
| **Experience** | Name, address and application scope, with a link to the experience record |
| **Page** | The route and element name of the current page, with a link to the page record, and the layout it sits in. A badge tells whether the page is *composed* (containers and widget instances) or *source-built* (a page file in a Lux project) |
| **Widgets on this page** | The widgets placed on the page itself, including nested ones, with links to the widget record and, on composed pages, to the widget instance |
| **Layout and shared widgets** | Widgets outside the page, such as those in the header and navigation |
| **Other components** | The other elements the page is built with, such as cards, tabs and buttons, with how often each occurs. Folded until you open it |
| **Pages in this experience** | Every route of the experience. Routes without parameters are links |

### Find What You See

- **Pick:** click the target button in the header, then click anything on the page. The inspector opens the widget it belongs to, or the component when it is not part of a widget.
- **Locate:** every widget has a Locate action that scrolls to it and outlines it. A widget that is placed more than once lists each occurrence, with its own Locate and its own widget instance.
- **Filter:** type in the box at the top to narrow widgets, components and pages. `Esc` clears it.
- **Copy:** hover a technical name to copy it.

The inspector follows you when you move to another page of the experience, and the refresh button reads the page again after it changed. Drag the header to move the panel out of the way, drag its left edge to resize it, and double-click the header to put it back. Its place is remembered.

### Inspect One Element

Pick an element, or click the name of a widget or component in the list, to see how it is set up:

| Section | What it shows |
|---|---|
| **Where it sits** | The elements around it, up to the page and its layout. Click one to inspect it |
| **Attributes** | The attributes set on the element |
| **Instance configuration** | For a widget placed on a composed page: the name, order, classes and properties on its widget instance record |
| **Inputs and state** | What the element was given and holds right now: its inputs, its internal state, and the data its server script and loader returned |

**Copy context** copies where the element is and the links to its records as Markdown, ready for a ticket, a colleague or a coding agent. It leaves the element's values out; **Copy context with values** adds them when you want them.

> **Note**
>
> **Pro Feature:** Inputs and state require an SN Utils Pro or Enterprise subscription. A 14-day free trial is available. Where it sits, attributes, instance configuration and Copy context are free.

When two occurrences of the same widget behave differently, inspect each: the difference is usually in the instance configuration or in the inputs.

### Record Links

A link says **Open record** only when the record is known. When the page does not name its record, the inspector looks it up first: **No record** means there is none, and **Find record** opens a list when several records match or the lookup was not allowed.

Many source-built pages place no widgets at all: the page renders everything itself, from its own code and framework components. The inspector then says that no widget record matches and lists those components under **Other components**.

A widget marked **built** comes from a Lux project. Change it in the project and deploy again: a change made on the record is overwritten by the next deploy.

### View Widget Source

> **Note**
>
> **Pro Feature:** Viewing widget source requires an SN Utils Pro or Enterprise subscription. A 14-day free trial is available.

Click **Source** on a widget to read its code without leaving the page:

- For a **built** widget, the instance only runs minified code. SN Utils shows the original source files the developer wrote, read from the widget's source map.
- For a widget written on the record, it shows the component as stored.
- The server script is shown below the component. Each part has a **Copy** button.

### Good to Know

- The widget list needs read access to the widget records. Without it, the experience, page and routes are still shown, and widgets you cannot read appear under **Other components**.
- The code of a source-built *page* is not available: the instance does not expose page components the way it exposes widgets.
- On a page that is not Lux, `/lux` tells you so and opens nothing.

## Find Experiences and Widgets

| Command | Action |
|---|---|
| `/luxe searchterm` | Search Lux experiences by title or URL. Picking one opens the experience |
| `/luxw searchterm` | Search Lux widgets by name or element name. Picking one opens the widget record |

## Lux in Code Search

[Code Search](https://snutils.com/docs/guide/slash-commands/code-search) includes Lux widgets (component code, server script and original source), page CSS and app shell CSS, so a search for a function or a class name also finds it in your Lux apps.
