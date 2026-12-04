---
title: "CSDM Overview, Snapshot & Lens"
description: "Understand the CSDM landscape, inspect instance signals, and assess the current record."
source: "https://snutils.com/docs/guide/csdm/csdm-lens"
section: "guide"
last_updated: "November 23, 2026"
---

# CSDM Overview, Snapshot & Lens

> Understand the CSDM landscape, inspect instance signals, and assess the current record.

> **Note**
>
> **Public Beta → Pro:** CSDM Snapshot, Overview, and the full record Lens are available during Public Beta. All three become SN Utils Pro features when the beta ends. [Compare plans →](https://snutils.com/docs/getting-started/community-vs-pro) · [About preview features →](https://snutils.com/docs/getting-started/preview-features)

CSDM tools turn CSDM 5 guidance into practical instance navigation and record-level checks.

## Open it

- Run `/csdm` on a record to open **CSDM Lens**.
- Run `/csdm` elsewhere to open **CSDM Overview**.
- From a form’s table-name menu, select **Show CSDM Snapshot** for inline context.

## CSDM Overview

The Overview shows an indicative instance pulse, live count badges, and direct links to important CSDM tables. Switch to **Interactive map** to explore the conceptual model:

- Single-click a concept for its explanation, table, and visible count.
- Double-click a concept to open its ServiceNow table list.
- Select a domain to highlight that area of the model.

## CSDM Lens

The Lens identifies the current record’s CSDM entity, domain, and adoption stage. It checks useful ownership, life-cycle, classification, and CMDB relationship evidence, and provides a copyable summary.

Use **Open overview** to move between the record assessment and the wider instance view, or **Record Atlas** to open the record as a [live ERD](https://snutils.com/docs/guide/lists-forms-ui/record-atlas) and follow its references (Pro).

> **Warning**
>
> The pulse and Lens provide alignment guidance based on visible evidence. They are not a CSDM maturity score or compliance certification.

## Data handling

The tools use the signed-in ServiceNow user’s existing session and permissions. They are read-only, install nothing in the instance, and do not send record data to SN Utils servers.
