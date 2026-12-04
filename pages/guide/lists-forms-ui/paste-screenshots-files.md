---
title: "Paste Screenshots & Files"
description: "Paste screenshots and files into ServiceNow records, control upload settings, and choose attachment encryption."
source: "https://snutils.com/docs/guide/lists-forms-ui/paste-screenshots-files"
section: "guide"
last_updated: "November 2, 2026"
---

# Paste Screenshots & Files

> Paste screenshots and files into ServiceNow records, control upload settings, and choose attachment encryption.

[Forms overview](https://snutils.com/docs/guide/lists-forms-ui/forms)

> **Default**
>
> PNG screenshot paste is free. Pasting files copied from Finder or Explorer requires Pro. Use CMD instead of CTRL on Mac.

## Paste Screenshots & Files

Adding screenshots normally requires saving to disk, opening a dialog, and uploading. With SN Utils, paste directly with CTRL-V on a saved record. Pro users can also paste files copied from Finder or Explorer the same way.

The image above shows the pill **after upload**, with the filename editor open. The countdown and Cancel control appear before upload.

### Turn Screenshot Paste On or Off

Open **Manage → Settings → Enduser Preferences → Screenshot Paste**. This switch is on by default. Turn it off if your instance already has a custom image-paste solution or you want ServiceNow's native paste handling to upload the image. Reload the ServiceNow tab after changing it. SN Utils then stops handling screenshot paste, preventing a second upload from SN Utils alongside your other solution.

Cancelling an individual upload is a temporary workaround. Turning off **Screenshot Paste** is the lasting setting when another solution should handle every paste. **Silent Screenshot Upload** only hides the upload pill; it does not stop uploads.

### The Paste Pill

A small floating pill appears in the bottom-right corner the moment an image is pasted:

- **Filename preview**: a unique timestamp-based filename (e.g. `screenshot_20261102_141205.png`) is generated so two pastes never collide. Click the name to rename before the upload starts.
- **Configurable countdown**: the pill shows a thin progress bar and commits the upload when it completes. During the countdown, click **Cancel** (or press **Esc**) to abort.
- **Native paste handling**: in Agent Workspace and Next Experience rich-text editors, SN Utils steps aside when it detects a native paste handler, helping avoid duplicate attachments. If duplicates persist, turn off **Screenshot Paste** so your instance handles the upload.
- **Screenshot Confirm Delay**: under **Manage → Settings → Enduser Preferences**, choose 0 to 6 seconds in 0.5-second steps. The default is 3 seconds; choose 0 for immediate upload. **Silent Screenshot Upload** hides the pill and bypasses this countdown, while still reporting failures.
- **Accessibility**: the pill announces its status via `aria-live`, respects `prefers-reduced-motion` (the countdown bar doesn't animate when reduced motion is requested), and can always be dismissed with **Esc**.

If your form has an Activity stream, the screenshot appears there immediately after the countdown commits.

This works both on Classic UI forms and when viewing records in Agent Workspace / Next Experience.

### Pasting Files (Pro)

The same pill also handles real files copied from Finder or Explorer: not just PNG screenshots. Copy a PDF, a Word or Excel document, a JPG, a ZIP, or any other file, then paste it with CTRL-V on a record:

- **Original name and type are kept**: unlike a screenshot (which gets a generated `screenshot_…` name), a pasted file keeps its real filename, extension, and content type.
- **Multiple files at once**: copy several files and paste them together; they line up in a single pill as a queue and upload one after another, each with its own progress, preview, and delete control.
- **File-type preview**: documents show a file-type badge (e.g. `PDF`, `DOCX`) in place of the image thumbnail, and you can still rename before the upload commits.

Pasting files is a Pro feature; pasting PNG screenshots stays free for everyone.

### Max Paste File Size

Under **Manage → Settings → Enduser Preferences**, the **Max Paste File Size** slider blocks pasted screenshots and files larger than the chosen limit before they upload, surfacing a clear error in the pill instead of a slow failed request. Leave it at **0** (the default) for no limit.

### Choose Encryption Before Pasting

On instances that encrypt attachments, you can choose the encryption behavior for each SN Utils paste.

1. Open a saved record and run `/att`.
2. Open **Settings** in the attachment preview.
3. Enable **Choose encryption before pasting**.

The option is **off by default** and saved for the current instance in this browser. When enabled, each paste pauses before uploading and offers three choices:

- **Keep instance default**: use the instance's normal attachment encryption behavior.
- **Use None**: request an upload without attachment encryption.
- **Cancel**: stop the SN Utils upload. You can also press **Esc** or close the pill.

One choice applies to every file in a batch. The prompt also appears in quiet mode or when the upload delay is zero. Your choice applies only to that paste; the next paste asks again.

To browse or manage the uploaded files, open [Attachment Preview](https://snutils.com/docs/guide/lists-forms-ui/attachment-preview).
