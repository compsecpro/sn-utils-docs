---
title: "Installing SN Utils"
description: "How to install the SN Utils browser extension on Chrome, Firefox, Edge, Safari, and other browsers."
source: "https://snutils.com/docs/guide/getting-started/installing"
section: "guide"
last_updated: "August 5, 2026"
---

# Installing SN Utils

> How to install the SN Utils browser extension on Chrome, Firefox, Edge, Safari, and other browsers.

## Install the Extension

The easiest way to install is via the [install page](https://snutils.com/install) — it detects your browser automatically and recommends the right version.

[Go to the Install Page →](https://snutils.com/install)

> **Info**
>
> Using a centrally managed work browser? See [Getting SN Utils Approved in Your Organization](https://snutils.com/docs/getting-started/organization-approval) for security-review links, managed deployment guidance, and help with approval.

### Supported Browsers

| Browser | Support |
|---|---|
| **Chrome** | Full support (recommended for all Chromium browsers) |
| **Edge** | Full support |
| **Firefox** | Full support |
| **Safari** | Supported (Node Switching and InstanceTag not available) |
| **Opera, Brave, Arc, other Chromium-based** | Use the Chrome version |

### VS Code Integration

- [sn-scriptsync VS Code Extension](https://marketplace.visualstudio.com/items?itemName=arnoudkooicom.sn-scriptsync) — Edit ServiceNow code in VS Code
- [sn-scriptsync Open VSX Extension](https://open-vsx.org/extension/arnoudkooicom/sn-scriptsync) — For Open VSX compatible editors

> **Default**
>
> **Tip:** Edge users who want the latest features can install the Chrome version instead of the Edge Add-ons version. Chrome Web Store updates are typically published within hours, compared to about a week for Edge Add-ons.

## Which Version to Install

SN Utils comes in two versions, each with a distinct icon so you can tell them apart at a glance:

|  | Version | Icon | Use when |
|---|---|---|---|
|  | **SN Utils** (regular) | Green | All your instances are on `*.service-now.com` |
|  | **SN Utils OnPrem** | Blue | Any instance uses a custom or local domain (e.g. `sn.acme.com`) |

The codebase for both versions is identical — you won't miss any features regardless of which one you choose. The only difference is in the **host permissions**: the regular version is locked to `*.service-now.com`, while OnPrem requests access to all URLs so it can run on any domain.

> **Note**
>
> **How to tell them apart:** After installation, look at the extension icon in your browser toolbar. A **green** icon means you have the regular (cloud) version, a **blue** icon means you have the OnPrem version.

> **Note**
>
> On **Edge**, **Firefox**, and **Safari**, the regular version also runs on `*.servicenowservices.com` domains. Chrome does not support this due to extension permission limitations.

## Troubleshooting

If you see the message **"SN Utils does not run on the current page!"**, you are likely using the standard extension on a non `service-now.com` domain. See:

- [SN Utils Does Not Run](https://snutils.com/docs/guide/getting-started/sn-utils-does-not-run)

> **Default**
>
> On Safari, Node Switching and InstanceTag features are not available. If you encounter issues on specific browsers, please report them!
