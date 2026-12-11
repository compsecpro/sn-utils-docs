---
title: "Browser Debugger Capture"
description: "Set up the SN Utils Debug edition and ScriptSync browser debugger for approval-free screenshots, console errors, network traffic, native dialogs, and page performance measurements."
source: "https://snutils.com/docs/guide/scriptsync/browser-debugger"
section: "guide"
last_updated: "December 10, 2026"
---

# Browser Debugger Capture

> Set up the SN Utils Debug edition and ScriptSync browser debugger for approval-free screenshots, console errors, network traffic, native dialogs, and page performance measurements.

The Debug edition gives your ScriptSync agent a deeper browser-debugging skill set: it can read console errors, monitor network traffic and response bodies, capture full pages or individual elements, handle native dialogs, and measure why a page is slow. Unlike the regular `take_screenshot` command, debugger screenshots do not require clicking the SN Utils extension icon for each new tab.

> **Warning**
>
> Browser debugger capture is an opt-in **Pro feature**. It requires both the **SN Utils Debug edition** browser extension and an active **Pro, Trial, or Enterprise** license.

## Why a Separate Debug Edition?

Chrome treats debugger access as a powerful permission. To keep the standard SN Utils extension's permission set minimal, the `chrome.debugger` permission and debugger adapter ship only in a separate build.

The regular SN Utils extension continues to support viewport screenshots after you approve the tab by clicking its extension icon. Use the Debug edition when you need automated capture or deeper diagnostics.

## Set It Up

### 1. Install the Debug edition

[Install SN Utils Debug from the Chrome Web Store →](https://chromewebstore.google.com/detail/sn-utils-debug/imjkemgdgfakdbobaoagilnoanibajeb)

Disable or remove the standard SN Utils extension before using the Debug edition on the same ServiceNow tab. Running two SN Utils builds together can cause duplicate scripts and inconsistent behavior.

### 2. Activate Pro or start a trial

Debugger automation requires an active Pro capability. If you do not already have Pro, [start a 14-day free trial](https://snutils.com/docs/getting-started/pro-trial).

Open the Debug edition's popup afterward and confirm that your Pro, Trial, or Enterprise status is active.

### 3. Connect via ScriptSync Helper

Click the new **Agent Helper (🤖)** icon in the SN Utils popup header (or type `/token` in the slash command popup). ScriptSync recognises the connected Debug edition and its Pro license; the remaining step is to allow your agent host to use the debugger.

### 4. Allow your agent host to use it

Attaching Chrome's debugger is off by default in both hosts, and each host has its own switch:

- **VS Code:** enable the setting `sn-scriptsync.browserDebugger.enabled`.
- **Standalone `snu` bridge (MCP without VS Code):** run `snu permissions set browserDebugger on`, then `snu restart`. `snu permissions` shows every gate and whether the running bridge has picked it up. Setting `SNU_ALLOW_BROWSER_DEBUGGER=1` in the MCP server's `env` block works too and takes precedence.

Until this is on, a screenshot of a tab without a grant asks you to click the SN Utils icon on that tab, and the other debugger commands answer `E_DISABLED`.

### 5. Verify the capability

Ask your AI agent to run `get_capabilities`, or call it through the ScriptSync Agent API / `snu` CLI. A ready setup reports:

```
{
  "cdp": {
    "available": true
  }
}
```

If `cdp.available` is false, its `reason` identifies the missing requirement:

| Reason | What to do |
|---|---|
| `E_CDP_UNAVAILABLE` | Install and use the SN Utils Debug edition |
| `E_PRO_REQUIRED` | Activate Pro, Trial, or Enterprise in the Debug edition |
| `E_DISABLED` | Turn on the Browser Debugger permission in your agent host (step 4) |
| `E_DEBUGGER_BUSY` | Close DevTools on the target tab and retry |

When ScriptSync recognizes the Debug edition, its connection log confirms that full-page capture, console errors, network responses, and native dialog handling are active.

## What It Enables

| Command | Capability |
|---|---|
| `capture_full_page` | Capture the viewport, an entire scrollable page, or one element selected with CSS |
| `start_network_capture` / `stop_network_capture` | Record request details, timing per request and response bodies while reproducing a problem. With `metadataOnly` it records timing, sizes and addresses only |
| `start_console_capture` / `stop_console_capture` | Collect console messages, log entries, and uncaught exceptions |
| `set_dialog_handler` / `clear_dialog_handler` | Handle and record native alerts, confirms, prompts, and before-unload dialogs |
| `start_lifecycle_capture` / `stop_lifecycle_capture` | Record when each frame navigates and reaches DOMContentLoaded, load, network idle and first paint |
| `get_load_timing` | Read navigation timing, long tasks and the ServiceNow load marks of each frame, after the page has loaded |
| `get_page_metrics` | Read JS heap, DOM nodes, event listeners and element counts per frame, and optionally the main-thread work during a short window |
| `debugger_detach` | Force the debugger to detach from the tab |

For a quick screenshot of the visible viewport, the free `take_screenshot` command remains available. Click the SN Utils icon on the target tab when prompted, then retry. Use `capture_full_page` when you want automation without that per-tab approval, the entire page, or a specific component.

## Find Out Why a Page Is Slow

The performance commands answer the questions you would otherwise work through in the DevTools Network and Performance panels, and hand the numbers to your agent. They are part of the Agent API of the ScriptSync VS Code extension and need the current Debug edition; an older one answers `E_UNSUPPORTED_HELPER`. The standalone `snu` bridge uses the debugger for screenshots only.

Ask your agent in plain words, for example:

> The incident form on dev takes long to open. Measure a load with the browser debugger in metadata-only mode and tell me whether the time goes to the server, the browser, or something else.

A typical measurement of one page load:

```
start_network_capture     (metadataOnly: true)
start_lifecycle_capture
→ navigate                (the page being measured)
stop_lifecycle_capture    (load milestones per frame, main-thread work)
stop_network_capture      (saveToFile: true; totals and the slowest requests come back, the full list goes to a file)
get_load_timing           (navigation timing, long tasks, ServiceNow load marks)
```

For a page that is sluggish while you work on it, `get_page_metrics` with `sampleMs` measures the work the tab does during a few seconds, and two calls some time apart show whether memory, DOM size or the number of event listeners keeps growing.

### What you get

| Question | Where the answer is |
|---|---|
| Is the server slow, or the browser? | `timing.waitMs` per request is the time waiting for the server. Long tasks and script time are the browser's own work |
| Which phase of a request takes the time? | `timing` per request: queueing, DNS, connect, TLS, send, wait and download, like the DevTools Timing tab. It also reports the protocol and whether the connection was reused |
| The shell or the page inside it? | Every result is per frame. `gsft_main` is the classic page inside the Next Experience shell, and `startedAfterMainMs` is how long after the shell it started loading |
| The instance, an extension, or a third party? | Each request has a `source` (where it went) and an `initiator` (who started it). The capture summary totals requests and bytes for both, and per resource type and per frame |
| Which extension adds load? | `byExtension` in the summary lists each browser extension with the files the page loaded from it and the requests its scripts started, also when a page library made the request for them. SN Utils itself is marked |
| What does ServiceNow itself report? | On classic pages `get_load_timing` returns the platform's own load marks (parse, css, script, database context) as phases |
| Is the page growing? | `get_page_metrics`: JS heap, DOM nodes, event listeners, and element counts per frame including shadow DOM |

Network entries and lifecycle events use the same browser clock and the same frame ids, so a request can be placed between the load milestones of its frame.

### Summary in the conversation, details in a file

A page load is hundreds of requests. With `saveToFile: true`, `stop_network_capture` and `stop_lifecycle_capture` answer with the summary and write the complete result to a JSON file under `captures/` in your workspace. Your agent then searches that file for the requests it needs, and the full list never passes through the conversation.

- Pass `fileName` to choose the name. An existing file is never replaced.
- The `captures/` folder gets a `.gitignore` when it is created. A file from a capture that was not metadata-only can hold response bodies and session headers, so keep it out of your repository and delete it when you are done.
- `summaryOnly: true` returns the summary and keeps the list nowhere.

### Metadata-only capture

`start_network_capture` with `metadataOnly: true` is the mode for performance work, and the one to use on a production instance:

- No response bodies and no submitted data. A request that sent data is only marked as such.
- Only headers that describe caching, compression and timing are kept, such as `Cache-Control`, `Content-Type`, `Content-Encoding`, `ETag` and `Server-Timing`. `Cookie`, `Set-Cookie`, `Authorization` and `X-UserToken` are never included.
- Credential-like query values are masked, for example `sysparm_ck=[redacted]`.

If you want bodies but not session headers, use `headers: "safe"` on a normal capture. A helper that cannot apply these restrictions refuses the capture; it never falls back to a full one.

`get_page_metrics`, `get_load_timing` and the lifecycle capture return numbers, frame addresses and a few fixed words only. To read a page's own timing they run a fixed, read-only script in each frame. Your agent cannot supply a script of its own through these commands, and text found on the page is not returned.

### Limits

- Chrome does not offer CPU profiles or heap snapshots to extensions. For function-level profiling use Chrome DevTools itself.
- The JS heap is reported for the tab as a whole. The Next Experience shell and the classic page inside it share one browser process, so the heap cannot be split between them; element counts can.
- A frame from another site, such as an embedded third-party page, runs in its own browser process. Its document request is listed, but the frame's own requests, DOM and timing are not.
- Main-thread work is counted only while it is being measured, so it is always reported for a window (a lifecycle capture, or `sampleMs`), never as a total since page load.
- One measurement is an observation. A first load and a cached load differ a lot, so measure twice before drawing conclusions.

## Chrome's Debugging Banner

While the debugger is attached, Chrome displays an unavoidable **"SN Utils started debugging this browser"** banner. One-shot commands (screenshots, `get_page_metrics`, `get_load_timing`) detach immediately, so the banner appears briefly. Network, console and lifecycle captures remain attached until their matching `stop_*` command runs.

Always stop streaming captures when finished. Use `debugger_detach` if a previous session left the banner open.

## Security and Scope

- Debugger commands act on the browser tab selected by the local Agent API caller. Explicit tab IDs and URL patterns can target other tabs supported by the Debug edition, so only use ScriptSync with agents and tools you trust.
- ScriptSync's Agent API remains local on `127.0.0.1` and requires its per-session token.
- A full network capture can include request and response headers, submitted data, response bodies, tokens, and other instance data. Review captured output before sharing it, and use `metadataOnly` when timing is all you need.
- Addresses of pages and requests are part of every result, including the performance commands. They can contain table names, record ids and query conditions.
- Only one debugger can control a tab at a time; Chrome DevTools and SN Utils cannot both attach simultaneously.

See [AI Agent Support](https://snutils.com/docs/guide/scriptsync/ai-agent-support) for the full Agent API command reference and security model.
