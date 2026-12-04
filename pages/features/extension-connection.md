---
title: "Extension Connection"
description: "Connect SN Utils to your account and resolve Free or Trial status after activation, a different account, or a missing Pro purchase."
source: "https://snutils.com/docs/features/extension-connection"
section: "features"
last_updated: "November 11, 2026"
---

# Extension Connection

> Connect SN Utils to your account and resolve Free or Trial status after activation, a different account, or a missing Pro purchase.

The SN Utils browser extension connects to your account through a secure activation token system.

## How It Works

The extension connection uses a two-token system for security:

1. **Activation Token** - A short-lived token (5 minutes) generated from the dashboard
2. **Extension Token** - A long-lived token stored in the extension after successful activation

This approach ensures:

- Tokens can't be intercepted and reused
- Each device is uniquely identified
- Access can be revoked per-device

## Connecting Your Extension

### Step 1: Install the Extension

Download SN Utils from the [install page](https://snutils.com/install) — it detects your browser and recommends the right version.

### Step 2: Connect the Browser to Your Account

1. Sign in to your [Dashboard](https://snutils.com/home) with the account that holds your license
2. Click **Connect Extension**, or open the [connect wizard](https://snutils.com/connect)
3. Follow the installation and permission steps shown for your browser
4. Click **Activate Now**

### Step 3: Retry on a Fresh ServiceNow Page

Reload any ServiceNow tabs that were open before activation, then retry the feature. Repeat the connection process in each browser or profile you use.

If automatic activation is unavailable, use the wizard's manual activation option. Copy its token, open the extension popup's **About** tab, select **Activate Pro License**, paste the token and click **Activate**.

## Managing Connected Devices

From your dashboard, you can view and manage all connected devices.

### View Connected Devices

The "Active Devices" section shows all devices linked to your account:

| Information | Description |
|---|---|
| **Device Name** | Custom name (editable) or auto-detected browser |
| **Browser Type** | Chrome, Edge, Firefox, etc. with icon |
| **Device ID** | Truncated fingerprint for identification |
| **Activation Date** | When the device was connected |
| **Last Seen** | Most recent activity timestamp |

### Rename a Device

Give devices friendly names for easy identification:

1. Click the edit icon (✏️) next to the device name
2. Enter a descriptive name (e.g., "Work Laptop - Chrome")
3. Press Enter or click the checkmark

### Revoke Single Device

To disconnect a specific device:

1. Find the device in the list
2. Click the trash icon (🗑️)
3. The device is immediately deactivated

The extension on that device will sign out and require a new activation token.

## Device Limits

Your Pro subscription allows **unlimited devices** per user. To prevent abuse, new device activations are rate-limited:

- **5 new activations per hour** per user
- Existing devices don't count against this limit
- Rate limit resets after one hour

If you see "Too many activations", wait an hour before adding new devices.

## Troubleshooting

### Connected, but Still on Free or Trial

An **activation code connects a browser to the license already on your snutils.com account**. It does not purchase Pro or turn a trial into a paid license. A license key supplied by your organization is different: [claim that license key](https://snutils.com/docs/features/license-keys) on your account before connecting the browser.

If you have paid but still see Free or Trial, compare the account email with the email used for the purchase. Sign in with the account that owns the license, reconnect through [the connect wizard](https://snutils.com/connect), and reload the ServiceNow page. Your snutils.com account is separate from your ServiceNow login and does not change your instance roles.

If the paid license is missing from the correct account, or you need to transfer it between accounts, [contact support](https://snutils.com/home/support) with the purchase email and receipt or order reference. Do not buy a second subscription just to troubleshoot activation.

### Token Expired

Activation tokens expire after 5 minutes. If your token has expired:

1. Return to the dashboard
2. Generate a new token
3. Try again

### Already Activated

If the extension shows it's already activated but you want to switch accounts:

1. Sign in to snutils.com with the desired account
2. Open the [connect wizard](https://snutils.com/connect)
3. Check the account shown and click **Activate Now** to reconnect this browser
4. Reload your ServiceNow tabs

### Connection Issues

If the extension can't connect:

1. Check your internet connection
2. Ensure you have an active subscription
3. Try generating a new token
4. Contact support if issues persist

## Security

- **Never share your activation token** — It grants access to your account
- **Revoke unused devices** — Keep your device list clean
- **Monitor device activity** — Check "last seen" timestamps regularly
