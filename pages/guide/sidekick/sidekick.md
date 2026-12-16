---
title: "Sidekick"
description: "A suite of debugging tools that float alongside your ServiceNow instance in a Picture-in-Picture window."
source: "https://snutils.com/docs/guide/sidekick/sidekick"
section: "guide"
last_updated: "December 15, 2026"
---

# Sidekick

> A suite of debugging tools that float alongside your ServiceNow instance in a Picture-in-Picture window.

> **Note**
>
> **Pro Feature** — Sidekick requires an SN Utils Pro subscription. [Compare plans →](https://snutils.com/docs/getting-started/community-vs-pro)

Sidekick is a floating debugging suite that opens in a separate window next to your ServiceNow instance. Inspect System logs, Flow logs, client state, session details, URL parameters and UI Builder page state without leaving your current page.

## How It Works

Under **Manage → Settings → Sidekick → Window mode**, choose **Popup** for a regular window or **Always on top** to keep Sidekick visible over other applications. The default is Popup. Always on top uses the [Document Picture-in-Picture API](https://developer.chrome.com/docs/web-platform/document-picture-in-picture/) where the browser supports it.

You can resize and reposition the Sidekick window to fit your workflow — dock it to the side, keep it in a corner, or drag it to a second monitor.

## Browser Requirements

Sidekick requires a Chromium-based browser that supports Document Picture-in-Picture:

| Browser | Minimum Version | Supported |
|---|---|---|
| Chrome | 116+ | Yes |
| Edge | 116+ | Yes |
| Firefox | — | Not yet |
| Safari | — | Not yet |

## Opening Sidekick

There are several ways to open Sidekick and its tools:

### Via Slash Commands

Type any Sidekick command in the slash command bar:

| Command | Tool |
|---|---|
| `/sk` | Open Sidekick (last used tool) |
| `/sklog` | Log Viewer |
| `/skclientstate` | Client State Viewer |
| `/sksession` | Session Inspector |
| `/skurl` | URL Doctor |
| `/skform` | Form Analyzer |
| `/skrl` | Related Lists |
| `/ai` | Sidekick AI |

### Via the Sidekick Button

When Sidekick is available, a small button appears in the ServiceNow interface. Click it to open the last-used tool, or hover for a menu of all tools.

## The Tools

Sidekick includes specialized debugging tools and an AI assistant, each focused on a different aspect of your ServiceNow environment:

### [Log Viewer](https://snutils.com/docs/guide/sidekick/log-viewer)

Click a TXId in System logs or choose **Trace** beside a flow name to follow one execution. Run `/sklog` from a transaction, flow context or flow log form to open the matching entries.

### [Client State Viewer](https://snutils.com/docs/guide/sidekick/client-state)

Inspect the client-side state of Next Experience components. See what data flows through the UI framework in real-time.

### [Session Inspector](https://snutils.com/docs/guide/sidekick/session-inspector)

View your current session details at a glance: user info, roles, groups, and active update set. No more navigating to sys_user or checking the update set picker.

### [URL Doctor](https://snutils.com/docs/guide/sidekick/url-doctor)

See and edit all URL query parameters for the current page. Quickly toggle parameters, add new ones, or remove existing ones.

### [Form Analyzer](https://snutils.com/docs/guide/sidekick/form-analyzer)

Analyze everything that affects the current form: UI policies, client scripts, business rules, ACLs, data policies, and UI actions. Includes a real-time field monitor that tracks value changes as you work.

### [Related Lists](https://snutils.com/docs/guide/sidekick/related-lists)

Discover all related lists for the current record, see record counts for each, and find relationships with data that aren't displayed on the form. Highlights hidden related lists and lets you navigate directly to any related list.

### [Sidekick AI](https://snutils.com/docs/guide/sidekick/sidekick-ai)

An AI assistant that understands your current page context. Ask questions about ServiceNow scripting, get help writing GlideRecord queries, or debug issues — all with awareness of the table and fields you're working with. Opt-in required; disabled by default.

## Tips

- **Keep it open** — Sidekick persists across page navigations within your instance. Open it once and it stays with you.
- **Switch tools** — Use the tab bar at the top of the Sidekick window to switch between tools without reopening.
- **Resize freely** — Drag any edge of the window to resize. Your preferred size is remembered.

## Related

- [Log Viewer](https://snutils.com/docs/guide/sidekick/log-viewer) for system and flow logs
- [Client State Viewer](https://snutils.com/docs/guide/sidekick/client-state) — Next Experience state inspection
- [Session Inspector](https://snutils.com/docs/guide/sidekick/session-inspector) — User, roles, and session details
- [URL Doctor](https://snutils.com/docs/guide/sidekick/url-doctor) — URL parameter management
- [Form Analyzer](https://snutils.com/docs/guide/sidekick/form-analyzer) — Form entities, fields, and real-time field monitoring
- [Related Lists](https://snutils.com/docs/guide/sidekick/related-lists) — Discover related lists, record counts, and hidden relationships
- [Sidekick AI](https://snutils.com/docs/guide/sidekick/sidekick-ai) — Contextual AI assistant for ServiceNow development
