---
title: "Backup & Sync"
description: "Back up SN Utils settings and sync cloud resources across devices. Understand why snippets, commands, and switches are marked Not Included in a settings backup."
source: "https://snutils.com/docs/features/backup-sync"
section: "features"
last_updated: "November 17, 2026"
---

# Backup & Sync

> Back up SN Utils settings and sync cloud resources across devices. Understand why snippets, commands, and switches are marked Not Included in a settings backup.

> **Note**
>
> **Pro Feature** — Cloud Backup & Sync requires an SN Utils Pro subscription. [Compare plans →](https://snutils.com/docs/getting-started/community-vs-pro)

**Settings backups and resource sync serve different purposes.** A settings backup saves your local extension configuration. Cloud-managed snippets, commands, and switches are stored as separate records and reach your browsers through **Sync Resources**.

*Backup & Sync separates resource sync, usage data collection, and daily settings backups.*

## What Gets Backed Up

| Data Type | Description |
|---|---|
| **Settings backup** | Local extension settings, keyboard shortcuts, and eligible legacy data |
| **Resource sync** | Cloud-managed snippets, commands, switches, and selected shared resources |
| **Instance sync** | Per-instance configuration handled by [Instance Sync](https://snutils.com/docs/features/instance-sync) |

### Why Snippets, Commands, and Switches Say "Not Included"

**Not Included** describes the settings backup, not whether your cloud resources are stored safely. Check that those resources appear on your snutils.com account and that **Sync Resources** is enabled in **Manage → Backup & Sync**. Use **Refresh** there to pull them into the current browser. Restoring a settings backup is not the way to recover a deleted cloud resource.

Commands installed from public or unlisted sharing links are local to that browser and are excluded from both resource sync and cloud backups. See [Shared Commands](https://snutils.com/docs/guide/slash-commands/shared-commands) before relying on another device having them.

## Creating a Backup

### From the Extension

1. Open the Manage page (click the gear icon in the popup header)
2. Open **Backup & Sync**
3. In **Your Backups**, click **Create Backup**
4. Wait for the success message and confirm the backup appears in the list

### Automatic Backups

Enable **Daily Auto-Backup** in **Backup & Sync** to back up your extension settings every 24 hours. Check the last-backup time there, or use **Run now**. Create a backup yourself before a major settings change rather than assuming one was made automatically.

## Restoring from Backup

### On a New Device

1. Install the extension and activate it with your license
2. Open the Manage page and go to **Backup & Sync**
3. Select the backup you want to use
4. Choose **Merge** to add missing items while keeping your current values, or **Restore** to apply the backed-up settings over current values. Read the confirmation before continuing

Your settings will be applied immediately. Refresh any open ServiceNow pages to see the changes.

### On Your Current Device

Create a backup of your current configuration before restoring older settings:

1. Open the Manage page
2. Go to **Backup & Sync**
3. Browse **Your Backups**
4. Use **Merge** for missing items, or **Restore** when you intend to replace settings with the saved values

## Managing Backups

### View All Backups

From the Manage page:

1. Go to **Backup & Sync**
2. See a list of all your backups with:
  - Backup name
  - Source device
  - Size
  - Date created

### Delete Old Backups

To free up space:

1. Go to your backup list
2. Click the trash icon on backups you no longer need
3. Confirm deletion

## Storage Limits

Your Pro subscription includes:

| Limit | Amount |
|---|---|
| **Max backup size** | 5 MB per backup |
| **Total storage** | 50 MB |
| **Max backups** | 20 |

Most users never hit these limits. A typical full backup is only 2-10 KB.

## Sync Across Devices

Backups enable seamless device switching:

1. **Work Computer** — Make changes, they're backed up
2. **Home Computer** — Restore latest backup, same setup
3. **New Laptop** — Activate extension, restore backup, ready to go

## Best Practices

### Regular Backups

- Create a backup before making major changes
- Keep 2-3 recent settings backups

### Organizing Backups

- Use the backup date and source device to identify versions
- Delete old backups you won't need
- Use **Merge** when you want to add missing items while retaining current values

## Troubleshooting

### Backup Failed

If backup creation fails:

1. Check your internet connection
2. Verify your license is active
3. Check if you've hit storage limits
4. Record the exact error and [contact support](https://snutils.com/home/support) if it persists

### Restore Not Working

If settings don't apply after restore:

1. Refresh all open ServiceNow pages
2. Check the Manage page for errors
3. Try restoring again
4. Contact support if issues persist

### "Storage Quota Exceeded"

You've hit the 50 MB total limit:

1. Go to your backup list
2. Delete old or unnecessary backups
3. Try creating your backup again

## Privacy & Security

- **Encrypted storage** — Backups are stored securely in the cloud
- **Your data only** — Only you can access your backups
- **No sensitive data** — Backups contain settings, not passwords or tokens
- **Delete anytime** — Remove any backup permanently
