---
title: "Log Viewer"
description: "Trace a ServiceNow transaction by TXId or follow a single flow execution in Sidekick. Search and filter System logs and Flow logs with /sklog."
source: "https://snutils.com/docs/guide/sidekick/log-viewer"
section: "guide"
last_updated: "December 15, 2026"
---

# Log Viewer

> Trace a ServiceNow transaction by TXId or follow a single flow execution in Sidekick. Search and filter System logs and Flow logs with /sklog.

> **Note**
>
> **Pro and trial.** Log Viewer uses your current ServiceNow session. You need read access to the logs you want to view.

Use `/sklog` or choose **Log Viewer** on [Sidekick Home](https://snutils.com/docs/guide/sidekick/sidekick). The floating window checks for new entries every three seconds, with the newest entries at the top. You can keep it open while you reproduce an issue.

## Trace a transaction

Suppose a catalog request fails. Search for `error` in **System logs** and press **Enter**. You might see errors from several requests, even in the same second.

1. Find the failed request and click its TXId, for example `tx:a1b2c3d4e5f6`. The viewer keeps only entries from that transaction that match your other filters.
2. Clear the search text and press **Enter** to include earlier steps that did not mention the error. Widen **Range** if the request started earlier.
3. Click the highlighted TXId again to remove the transaction filter.

You can also paste a 12-character TXId or a 32-character transaction `sys_id` into **TXId**. The viewer uses the first 12 hexadecimal characters to match System logs. Entries without a TXId have no transaction button.

## Follow one flow execution

Select **Flow logs** under **Source**. Search by message, flow name or action, then click **Trace** beside a flow name. This isolates one execution, even if several runs share the same name. The linked name opens the flow context in ServiceNow.

In this example, the manager was missing. Read from the bottom up to see how the flow found a fallback approver and continued.

Tracing a flow automatically selects **All** so you can see older steps. Click **Filtered** to remove the context filter and restore your previous range. Clearing the context ID and pressing **Enter** or switching to **System logs** also restores that range. If you choose a range yourself while tracing, that choice is remembered.

## Start from a ServiceNow record

On a saved flow context, flow log or transaction form, click **[SN Utils] Trace in Sidekick** or run `/sklog`. A flow log uses its **Context** reference. A transaction uses its TXId. If the context is unavailable, you can enter the ID yourself.

When Sidekick shows **Page changed**, click **refresh** in the banner to pick up the new record. The viewer updates in the same window.

## Slash command examples

| Command | What it opens |
|---|---|
| `/sklog` | Use the current record when recognized. |
| `/sklog system error` | Search System logs for `error`, even from a flow form. |
| `/sklog a1b2c3d4e5f6` | Follow a transaction by its 12-character TXId. |
| `/sklog tx a1b2c3d4e5f6 approval` | Search that transaction for `approval`. The `tx` prefix also accepts a full transaction `sys_id`. |
| `/sklog flow approval` | Search Flow logs for `approval` across executions. |
| `/sklog flow c0d486360b7a41008f2d109fd63a7ea9` | Follow one flow context. |
| `/sklog ctx c0d486360b7a41008f2d109fd63a7ea9 approval` | Search within that flow execution. |

A 32-character ID on its own normally searches log text. On a flow page or while viewing Flow logs, it selects a flow context. On a transaction form it can identify a transaction. Use `tx` or `ctx` to make your intent explicit.

## Refine the results

- **Range** starts at **5m**. Choose **1h**, **Today** or **All** to look further back. **Today** starts at midnight in instance time. If the selected range returns no results, click **Search all logs** to widen it without retyping the filter. **All** can be slower on busy instances.
- Under **Levels**, choose one or more severities. Click a level on a row to toggle it, or use **Clear** beside the levels to show all severities. Flow logs offer error, warning, info and debug. System logs also offer fatal and trace.
- **Search** matches messages and sources in System logs, or messages, flow names and actions in Flow logs. Press **Enter** or use **Refresh** to apply your changes.
- **Open in Platform** opens the corresponding ServiceNow list with the same filters. Click a linked record ID in a message to open that record when the table is known, or search for the ID otherwise.
- **Pause** stops polling while you inspect results. Selecting text also pauses updates while you copy it.
- **Clear logs** clears the viewer and its search filters. It leaves the records in ServiceNow untouched.

## Related

- [Sidekick overview](https://snutils.com/docs/guide/sidekick/sidekick)
- [Session Inspector](https://snutils.com/docs/guide/sidekick/session-inspector)
