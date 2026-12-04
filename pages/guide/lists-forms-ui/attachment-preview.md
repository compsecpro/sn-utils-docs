---
title: "Attachment Preview"
description: "Browse, search, preview, and manage ServiceNow attachments without downloading each file."
source: "https://snutils.com/docs/guide/lists-forms-ui/attachment-preview"
section: "guide"
last_updated: "November 13, 2026"
---

# Attachment Preview

> Browse, search, preview, and manage ServiceNow attachments without downloading each file.

[Forms overview](https://snutils.com/docs/guide/lists-forms-ui/forms)

## Attachment Preview

When a record has attachments, SN Utils opens a full-featured preview dialog so you can browse and inspect files without downloading them one by one.

The screenshot shows **Image gallery**, a Pro feature. The standard preview opens one attachment at a time.

### Opening the Preview

- **Classic UI**: click the magnifying glass icon that appears next to the native attachment area on any form with attachments.
- **Agent Workspace / Next Experience**: type `/att` in the slash popup, or click the floating launcher pill that appears on records with attachments. The pill shows a live count and updates automatically when a screenshot paste or drag-and-drop upload lands on the current record. The launcher can be toggled globally from the preview's Settings popover.

The dialog is draggable, resizable (corner and sidebar resizers), and remembers its size between sessions. It follows the SN Utils theme (Dark, Light, or Match ServiceNow for Pro) and responds to full keyboard navigation: arrow keys, **j**/**k**, **Home**/**End** to step through files, **Esc** to close.

### Viewers

- **Images**: transform-based zoom, pan, rotate, fit-to-window, 100%, and copy-to-clipboard.
- **Text and code**: syntax-highlighted Monaco read-only editor with language auto-detection (Pro).
- **HTML**: **Rendered** and **Raw** tabs switch between the displayed page and its source, and the preview remembers your choice. The rendered page cannot run scripts or load remote content, so images and stylesheets hosted elsewhere do not appear.
- **JSON**: interactive tree view with copy path and a formatted Raw tab (Free and Pro), plus tree search and a Monaco Raw tab with Find (Pro).
- **CSV**: themed, sortable grid with search, virtualized rendering, and Copy-as-TSV.
- **PDF, video, audio, Office**: rendered inline in a themed container.
- **Email**: RFC822 `.eml` parser shows headers and body inline; `.msg` files render as a themed table or fall back to a download card.
- **Calendar**: `.ics` files are parsed into a themed event grid.

### Actions

Common actions live in the header and the sidebar:

- **Open** the attachment in a new tab
- **Download** the original file
- **Copy link** to the attachment record
- **Delete** (with a styled confirmation dialog)
- **Inline rename**: click the filename to rename in place (Pro)

### Pro Features

When a Free-plan user clicks a Pro-only action, an in-dialog modal explains the feature and offers a one-click **Start trial** button (no credit card, 14 days).

- **Drag & drop upload**: drop files onto the dialog to attach them to the current record.
- **Monaco editor**: full syntax highlighting for text, code, logs, JSON raw mode, and XML (with pretty-print).
- **Bulk actions**: multi-select with a checkbox column, then zip download or delete in one go.
- **Duplicate detection**: groups files with the same extension and byte size so near-duplicates from repeated pastes are easy to clean up; click **Select duplicates** to toggle the selection.
- **Advanced insights**: log file Monarch highlighting, JSON tree search, XML pretty-print.
- **Image gallery**: thumbnail grid view for records with many screenshots.

### License Badge and Settings

A compact license badge in the titlebar shows your current tier (Free / Trial / Pro / Enterprise). The **Settings** popover in the titlebar lets you toggle the Workspace launcher pill and enable [Choose encryption before pasting](https://snutils.com/docs/guide/lists-forms-ui/paste-screenshots-files#choose-encryption-before-pasting) for the current instance. It also shows the Pro feature overview for Free and Trial users.

A small `/att` hint is shown in the header as a reminder that the dialog can always be opened with the slash command in Workspace surfaces.

For clipboard uploads and upload settings, see [Paste Screenshots & Files](https://snutils.com/docs/guide/lists-forms-ui/paste-screenshots-files).
