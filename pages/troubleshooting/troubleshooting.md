---
title: "Troubleshooting"
description: "Solutions for SN Utils errors: Extension context invalidated, Compare not working after an update, browser restart recovery, and missing Header Pickers (/hpt)."
source: "https://snutils.com/docs/troubleshooting/troubleshooting"
section: "troubleshooting"
last_updated: "November 17, 2026"
---

# Troubleshooting

> Solutions for SN Utils errors: Extension context invalidated, Compare not working after an update, browser restart recovery, and missing Header Pickers (/hpt).

> **Check**
>
> **TL;DR: try these quick fixes first.**
>
> 1. **Reload the ServiceNow tab.** Open tabs keep running the previous extension code and settings until they reload.
> 2. **Check for one SN Utils only.** Keep a single variant (regular, OnPrem, or Debug) enabled, and make sure it is allowed on the site.
> 3. **Fully quit and restart the browser.** Closing the window is not enough: use **Cmd+Q** on macOS or **Exit** from the browser menu on Windows/Linux, then reopen and retry.
> 4. **Retry with other extensions disabled**, or in a second browser, to rule out a conflict.
>
> **Still broken? Send a report we can reproduce.** Include:
>
> - Exact SN Utils version and variant, browser version, and operating system
> - Numbered steps from opening the page to the failure, on a standard table where possible
> - Expected result versus actual result, and whether it fails every time
> - Which of the steps above you tried, and the result of each
> - Console errors from the affected tab, or "no console errors"
>
> "It stopped working" is not enough for us to investigate. The full checklist and a copy-paste ticket template are in [Before Reporting a Bug](https://snutils.com/docs/troubleshooting/before-reporting-a-bug).

The sections below cover the most common issues and their solutions.

## Common Issues

### Extension Context Invalidated or Compare Not Working After an Update

If an SN Utils action such as **Compare** fails and the console shows **"Extension context invalidated"**, the page may still be using the extension context from before a background update. **Save your work, fully quit the browser and reopen it**, then reload the ServiceNow page and retry. Use **Exit** from the browser menu on Windows/Linux or **Cmd+Q** on macOS; closing one tab or window is not a full restart. A page reload alone may not be enough: restarting Edge resolved a confirmed Compare case where reloading did not help. If the error persists after restarting, follow [Before Reporting a Bug](https://snutils.com/docs/troubleshooting/before-reporting-a-bug).

### SN Utils Does Not Run

If you see the message **"SN Utils does not run on the current page!"**, you're likely using the standard extension on a non `service-now.com` domain.

**Solution:** Install the [OnPrem version](https://snutils.com/docs/guide/getting-started/installing) of the extension, which supports custom domains.

See the full guide: [SN Utils Does Not Run →](https://snutils.com/docs/guide/getting-started/sn-utils-does-not-run)

### Extension Not Appearing

If SN Utils features don't appear after installation:

1. **Check the URL**: Make sure you're on a ServiceNow instance (ends with `.service-now.com` or your custom domain for OnPrem)
2. **Reload the page**: Some features require a page refresh after installation
3. **Check extension permissions**: Open your browser's extension settings and verify SN Utils has access to the current site
4. **Disable conflicting extensions**: Other ServiceNow extensions can sometimes conflict

### Features Work Only Intermittently (Both Versions Installed)

If technical names only show after refreshing or retrying a slash command, and other features respond intermittently, check whether **both** the standard and OnPrem extensions are installed and conflicting on the same page. Keep just one: remove or disable the standard version (OnPrem also runs on `service-now.com`).

See the full guide: [Running both versions →](https://snutils.com/docs/guide/getting-started/sn-utils-does-not-run#running-both-versions-at-once)

### Application or Update Set Picker Missing on One Instance

If **Header Pickers** is enabled but the pickers disappeared on one instance, you may have clicked their small **×** button. Run **`/hpt` on that instance and reload the page** to restore them. The per-instance visibility setting is separate from the global setting, so toggling the global option may not bring them back. See [Next Experience Header](https://snutils.com/docs/guide/lists-forms-ui/other-uis#next-experience-header).

### Features Missing or Not Working After an Update or Setting Change

SN Utils updates install in the background, and most settings are applied when a page loads. Browser tabs that were already open keep running the previous code or settings until they are reloaded.

1. **Reload affected tabs**: Refresh the open ServiceNow tab(s) after the extension updates or after changing a setting
2. **Check feature settings**: Verify the relevant option on the Manage page, then reload
3. **Check the changelog**: Some features may have moved or been renamed
4. **Restart the browser**: If something still looks off, fully quit and reopen the browser

### Cloud Sync Not Working

If your data isn't syncing across devices:

1. **Check your connection**: Open the popup and verify you see a green connected status
2. **Force a sync**: Click the sync button on the Manage page
3. **Check your subscription**: Cloud sync requires an active Pro subscription
4. **Different accounts**: Make sure you're signed into the same SN Utils account on both devices

### Sidekick Won't Open

Sidekick requires the Document Picture-in-Picture API:

1. **Check your browser**: Chrome or Edge version 116 or later is required
2. **Check pop-up blockers**: Some ad blockers or pop-up blockers can prevent the PiP window
3. **Try another tab**: Close all Sidekick windows and try opening from a fresh tab

### Slash Commands Not Responding

If the slash command bar doesn't open when you type `/`:

1. **Check the location**: Slash commands open from the ServiceNow filter navigator
2. **Check for focus**: Click on the filter navigator first, then type `/`
3. **Check settings**: Make sure slash commands are enabled on the Manage page (Settings tab)

### Browser Asks for a Username and Password When Opening the Popup

If your instance sits behind HTTP basic authentication and the browser shows its native login dialog when you open the SN Utils popup, this is a **known issue we are still investigating**. A full browser restart has helped some users as a workaround.

See the full guide: [Basic-Auth Login Prompt →](https://snutils.com/docs/troubleshooting/basic-auth-login-prompt)

### API-Dependent Features Not Working on Some Instances

SN Utils authenticates its API requests with ServiceNow's per-session secure token (`g_ck`), and deliberately skips API calls on pages where no token is available: this avoids authentication errors and browser login prompts.

If features that talk to the instance API (such as the InstanceTag clock's timezone auto-detection) don't work on a particular instance, the instance may be running with `glide.security.use_csrf_token` set to `false`, which can leave pages without a session token.

This can also affect **Code Search**: it may work when opened from a page with the ServiceNow navigator, yet fail from a standalone form on the same instance. Check the page's session-token availability before treating this as a browser-specific GraphQL problem. Do not include session-token values in a support report.

**Recommendation:** Keep `glide.security.use_csrf_token` set to `true` (the ServiceNow default). It is part of ServiceNow's Instance Security Hardening guidance, classified as mandatory: disabling it exposes the instance to Cross-Site Request Forgery attacks. Changing it requires the `security_admin` role via **System Properties** (`/sys_properties_list.do`). For the InstanceTag clock specifically, you can always set the timezone manually in the per-instance settings as a workaround.

### Node Switching Not Working

Node switching (the [Nodes tab](https://snutils.com/docs/guide/getting-started/popup-window) in the popup) works through the load balancer's session routing, so whether it works **depends entirely on how your instance's load balancer is set up**. Standard ServiceNow cloud configurations are supported; OnPrem instances and custom load balancers may behave differently. Recent Safari versions support the required cookies API, but node switching may still be less reliable there than in Chrome, Edge, or Firefox.

If node switching doesn't work on your instance, you can [open a support ticket](https://snutils.com/home/support) with your [troubleshooting results](https://snutils.com/docs/troubleshooting/before-reporting-a-bug), including instance type (cloud or OnPrem), browser, and what happens when you try to switch. We'll take a look, but since this depends on infrastructure outside the extension's control, **we can't guarantee we can make it work** for every setup.

### ScriptSync Widget HTML, Brave and Safari Errors

- **`template.html` changes `<script` to `&lt;script` only when syncing:** ask your instance administrator to review REST input sanitization. See [Script Tags Escaped When Saving Widget HTML](https://snutils.com/docs/guide/scriptsync/widgets#script-tags-escaped-when-saving-widget-html).
- **ScriptSync fails only in Brave:** compare the helper tab error with site-specific Shields blocks. See [Brave connection troubleshooting](https://snutils.com/docs/guide/scriptsync/vscode-sync#scriptsync-does-not-connect-in-brave).
- **"User Not Authenticated" in Safari:** verify the instance session and refresh an expired token before retrying. See [Safari authentication troubleshooting](https://snutils.com/docs/guide/scriptsync/vscode-sync#user-not-authenticated-in-safari).

## Getting Help

Before opening an extension bug report, complete [Before Reporting a Bug](https://snutils.com/docs/troubleshooting/before-reporting-a-bug) and include your test results. Then [open a support ticket](https://snutils.com/home/support) with the reproduction steps, browser and instance comparisons, and console output. Keep follow-up results in the same ticket.

For billing, account access, or feature requests, [open a support ticket](https://snutils.com/home/support) directly. If you cannot sign in, email [support@snutils.com](mailto:support@snutils.com).

## Reference Pages

- [Keyboard Shortcuts](https://snutils.com/docs/guide/keyboard-shortcuts): Complete reference of all keyboard shortcuts
- [SN Utils Does Not Run](https://snutils.com/docs/guide/getting-started/sn-utils-does-not-run): Detailed troubleshooting for OnPrem instances
