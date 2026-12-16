---
title: "SN Utils Header and Picker Pill"
description: "Your instance, scope, update set and a Tools menu at the top of Lux, portals and popped-out forms and lists, Tools in the Next Experience header, or a compact pill with the scope and update set. Chosen per instance from the popup or with /htt. The Lux pill is free; the header is Pro."
source: "https://snutils.com/docs/guide/lists-forms-ui/sn-utils-header"
section: "guide"
last_updated: "December 15, 2026"
---

# SN Utils Header and Picker Pill

> Your instance, scope, update set and a Tools menu at the top of Lux, portals and popped-out forms and lists, Tools in the Next Experience header, or a compact pill with the scope and update set. Chosen per instance from the popup or with /htt. The Lux pill is free; the header is Pro.

Where ServiceNow hides your application scope and update set, or shows no header at all, SN Utils puts them back in view. You choose per instance how:

- **Header:** a row at the top of the page with your instance, the scope and update set, and a **Tools** menu.
- **Pill:** a small pill with only the scope and update set.
- **Off:** neither.

> **Note**
>
> **Pro Feature:** The SN Utils header, the Tools menu and the pill on popped-out forms and lists require an SN Utils Pro or Enterprise subscription. A 14-day free trial is available. The pill in the Lux shell is free.

## Choose Header, Pill or Off

Open the SN Utils popup on a ServiceNow page. Its top bar shows the choice for the current instance:

- **Header** shows the SN Utils header and restores scope and update set pickers hidden on this instance.
- **Pill** shows the compact pill instead. It is offered where a pill exists: in the Lux shell, and on popped-out forms and lists.
- **Off** hides both on this instance, also after a reload.

You can also type `/htt` to switch the header on or off for the instance you are on. The choice is remembered per instance, so you can keep the header on in development and leave production quiet.

Turning the header on with `/htt`, the popup or the pill's bar icon also restores pickers hidden on this instance. You only need one action. If **Header Pickers** is turned off globally in settings, that setting still applies.

## What the Header Shows

From left to right:

- **`/`** opens the slash command popup with your recent commands, and closes it again.
- **Scope, update set and domain.** Click the scope to switch with `/sa`, the update set with `/su` and the domain with `/sd`. Alt+click the update set, or click the stacked icon next to it, for the [Update Set Manager](https://snutils.com/docs/guide/lists-forms-ui/update-set-manager). A Default update set is shown in red; you can turn this warning off in settings.
- **Your instance:** the [Instance Tag](https://snutils.com/docs/guide/lists-forms-ui/favicon-instancetag) name, colour and clock, with its run and settings buttons. The floating tag is hidden while the header shows it. If you have not set up an Instance Tag for this instance yet, click the name to configure one. In Next Experience this is optional; see below.
- **Tools** opens the Update Set Manager (`/usm`), the [Lux Inspector](https://snutils.com/docs/guide/lists-forms-ui/lux) (`/lux`, on Lux pages), [Code Search](https://snutils.com/docs/guide/slash-commands/code-search) (`/code`) and the [Script Runner](https://snutils.com/docs/guide/slash-commands/script-runner) (`/bgx`).
- **×** closes the header and the pill on this instance. A short hint shows `/htt`, which brings the header back.

The last item in Tools switches back: **Switch back to the pill** where a pill exists, otherwise **Turn off the SN Utils header**.

## Where It Appears

| Page | Header | Pill |
|---|---|---|
| **Lux shell** (`/aiux/ui/...`) | A full-width row above the shell. The shell gets shorter, so nothing is hidden behind it | Next to the sidebar, free |
| **Other Lux apps**, such as the Lux builder | A full-width row |  |
| **Next Experience** (`/now/...`) | Tools and the × at the right of the native header, after the avatar. The native header keeps its own scope and update set pickers, and your floating Instance Tag stays |  |
| **Portals and standalone pages**, including custom portal addresses, Workflow Studio, Background Scripts and catalog pages | A full-width row; the page makes room for it |  |
| **Forms and lists opened on their own** (for example `incident_list.do`) | A full-width row. Forms keep their bottom buttons in view and lists keep their paging | Bottom left |

### In Next Experience

In Next Experience the header stays in the native header bar, because a row above it would cut off the bottom of the page. That bar is busy already, so SN Utils adds only **Tools** and the × after the avatar. The scope and update set stay in the native pickers, and your floating [Instance Tag](https://snutils.com/docs/guide/lists-forms-ui/favicon-instancetag) stays where you dragged it.

Prefer the instance in the header? Open **Tools** and choose **Show the Instance Tag here**. It then sits before Tools, as on the Lux header, and the floating tag is hidden. **Hide the Instance Tag here** puts the floating tag back. Both are remembered per instance.

### The Pill

The pill shows the same scope, update set and domain, and clicks work as in the header. Hover it to see more:

- **The grip on its left** moves the pill. The place is remembered per instance; double-click the grip to put it back.
- **The bar icon** switches to the header.
- **The ×** hides the scope and update set on this instance, like `/hpt`.
- **Tools** (Pro) is the grid icon, with the same menu as the header.

On a form or list opened on its own, the pill sits at the bottom left:

In the Lux shell the pill appears only when the shell shows its own scope picker, so users without access to the picker do not see it. More about Lux in [Lux Experience](https://snutils.com/docs/guide/lists-forms-ui/lux).

## Header Pickers and `/hpt`

The scope and update set follow the **Header Pickers** setting, as they do in the Next Experience header. `/hpt` hides them on one instance and shows them again, without changing the setting for other instances.

The header does not depend on that setting: with the pickers hidden it stays, with your instance and Tools.

## Good to Know

- **Narrow windows:** labels drop, long names are shortened, and Tools and the × stay reachable. In Next Experience the native pickers get narrower first; with the Instance Tag in the header it goes next, and in the narrowest windows Tools steps aside.
- **Global search** in Next Experience gets the room it needs while you search.
- **Turning the header off** puts every page back exactly as it was, including the floating Instance Tag.
- The header and pill never appear in reference lookup popups or on login and download pages.
