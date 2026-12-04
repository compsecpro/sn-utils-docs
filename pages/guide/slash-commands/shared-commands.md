---
title: "Shared Commands"
description: "Install slash commands other people shared, publish your own to the public gallery or by unlisted link, and push updates to everyone who installed them."
source: "https://snutils.com/docs/guide/slash-commands/shared-commands"
section: "guide"
last_updated: "November 12, 2026"
---

# Shared Commands

> Install slash commands other people shared, publish your own to the public gallery or by unlisted link, and push updates to everyone who installed them.

Shared commands let you pass a slash command to anyone, inside or outside your team. Each one lives at a link on snutils.com, so people who install it see who made it and get your updates when you publish a new version.

Browse what others shared in the [shared command gallery](https://snutils.com/commands).

## What you need

| Action | Requirements |
|---|---|
| Browse the gallery | No account needed. |
| View a command's URL and install it | A free snutils.com account and the SN Utils extension for Chrome, Edge, or Firefox. Free and Trial include 5 active shared commands per browser. |
| Install more than 5 or publish your own | SN Utils Pro. Publishing is not included in the trial. |

## Installing a shared command

1. Open the command's page on snutils.com, from the [gallery](https://snutils.com/commands) or from a link someone sent you.
2. Sign in. A free snutils.com account is enough. Signed out, you see the command's name, description and author, but not its URL.
3. Check the URL it opens. The page shows it in full.
4. Click **Install in SN Utils**. SN Utils opens its own confirmation tab with the same details.
5. In the confirmation tab, review the command and click **Install**.
6. Open the slash palette on your ServiceNow instance and type the command. For example, `/appr` opens your pending approvals.

The destination URL shows what the command opens. For commands that accept a search term, `$0` is replaced by the text you type after the command.

Free and Trial users can keep **5 shared commands** active per browser; SN Utils Pro removes the limit. Your own commands, team commands and packs never count toward it.

Installed commands appear under **Manage > Commands > Installed from links**. From there you can remove one, open its page to update it, or choose which 5 stay active.

> **Note**
>
> Shared commands are stored in this browser only. They do not sync to your other browsers yet, and installing on another browser counts separately. Restoring a backup brings them back as inactive entries; open each page while signed in to install it again.

If you already have a command with the same name, yours wins. SN Utils warns you when a shared command has the same name as a built-in command.

## Updates

When the author publishes a new version, SN Utils shows **Update available** next to the command. Click **Update** to open the command's page, sign in if needed, and install the new version. Nothing changes until you confirm, and updating never uses another of your 5 slots.

## Sharing your own commands (Pro)

SN Utils Pro users can share a personal URL command from the [commands page](https://snutils.com/home/commands) on snutils.com. Create and test it first; see [Custom Commands](https://snutils.com/docs/guide/slash-commands/custom-commands) if you need help building one.

1. Click the **Share** icon next to your command.
2. Review **URL to share** and choose **Unlisted link** or **Public**.
3. Check your **Publish as** name. This is the author name recipients see.
4. Click **Create link** for an unlisted command, or **Publish** for a public command.
5. Copy the resulting link and send it to the people who need the shortcut.

| Option | Who can find it |
|---|---|
| **Unlisted link** | Only people who have the link. It is not searchable or indexed. |
| **Public** | Everyone. It appears in the [gallery](https://snutils.com/commands) and in search engines, with your publisher name as author. |

The first time you share, you choose the publisher name shown as author. A nickname is fine, and you can change it later; it is never your email address.

Sharing a link leaves your existing team access settings unchanged. Use [team sharing](https://snutils.com/docs/features/sharing) when you want to manage access through team membership.

An unlisted link is not a password. Anyone who has it can open it and forward it, so never share sensitive URLs this way.

After sharing, the command appears under **Shared commands** on the same page, with its link, version and install count.

- **Publish new version** makes your saved edits available to everyone who installed the command. Editing the original command alone does not update the shared version; recipients choose when to apply each published update.
- **Delist** removes the command from the gallery and blocks new installs. People who already installed it can keep using it.
- To move a public command to an unlisted link, delist it and share it again as unlisted. A command that was public may already have been copied or indexed, so it cannot become private afterwards.

Only URL commands can be shared. Script commands stay private or team-only. Command URLs must be instance paths or `https` links; `javascript:` is only allowed inside filters for helpers such as `gs.getUserID()`, `getMyGroups()` and date ranges.

If your Pro subscription ends, your links keep working for everyone who uses them. You can still delist them, but you cannot share new commands or publish new versions.

## Troubleshooting

| What you see | What to do |
|---|---|
| **Sign in to reveal** | Sign in to snutils.com to review the destination URL and install the command. |
| **Get SN Utils to install** | Install the extension in the same browser you use to open the command page, then reload the page. |
| A message to update SN Utils | Update the extension from your browser's store. Safari and the version from GitHub do not support shared-command installs. |
| An expired install confirmation | Return to the command page and click **Install in SN Utils** again to open a fresh confirmation. |
| The command is missing or inactive | Check **Manage > Commands > Installed from links** in the browser where you installed it. Free and Trial can have 5 active shared commands; restored commands need to be installed again from their links. |
| A different command runs | Your own command with the same name takes precedence. Check for a name conflict before changing or removing anything. |

## Reporting and revocation

Every command page has a **Report this command** link. The SN Utils team reviews reports and can revoke a command. Revoked commands are disabled for everyone who installed them the next time SN Utils checks for updates, which needs the browser to be online.

## Limits

- Shared commands install in the SN Utils extension for Chrome, Edge and Firefox. Safari and the version from GitHub do not support them.
- Sharing is limited to 10 public commands, 25 unlisted links and 20 new versions per day.
