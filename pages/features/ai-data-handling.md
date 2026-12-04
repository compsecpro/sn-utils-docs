---
title: "AI Integration & Data Handling"
description: "Integration design and exact data payloads for SN Utils AI features — written for security reviews and vendor onboarding."
source: "https://snutils.com/docs/features/ai-data-handling"
section: "features"
last_updated: "December 3, 2026"
---

# AI Integration & Data Handling

> Integration design and exact data payloads for SN Utils AI features — written for security reviews and vendor onboarding.

This page is the integration design reference for the AI features in SN Utils. It is written for security reviewers, procurement, and vendor-onboarding teams who need to know exactly how the extension talks to a Large Language Model (LLM) and what data is included in each request. It complements the high-level [Security & Privacy](https://snutils.com/security) overview and the [Privacy & Data Processing Agreement](https://snutils.com/legal/privacy-agreement).

> **Note**
>
> **Scope.** AI features are **Pro-only** and the AI code is removed entirely from the free build. Every AI request is made only on an explicit user action (clicking **Send** / **Generate**) — nothing is sent in the background.

## Architecture at a Glance

There are two user-facing AI features:

| Feature | Where it runs | What it's for |
|---|---|---|
| **Sidekick AI** | In-page assistant (Picture-in-Picture) on a ServiceNow tab | Scripting help and platform questions, aware of the current page |
| **AI Command Builder** | The SN Utils Manage page (an extension page) | Generating slash commands and code snippets from natural language |

Both follow the same integration principle:

> **Info**
>
> **The extension never calls an LLM provider directly.** All AI traffic goes to the SN Utils backend at `https://snutils.com/api`, authenticated with the user's Pro access token. The backend is the only component that talks to LLM providers. The browser extension has no API keys for, and no network path to, OpenAI / Anthropic / Google.

```
ServiceNow tab / Manage page
        │  (user clicks Send / Generate)
        ▼
SN Utils extension  ──HTTPS + Bearer token──▶  https://snutils.com/api/extension/ai/*
                                                        │
                                                        ▼
                                            LLM provider (OpenAI / Anthropic / Google)
```

The extension's Content Security Policy restricts outbound connections to `https://*.service-now.com` (the user's own instance) and `https://snutils.com`. There is no LLM-provider host in the allow-list, which makes a direct call impossible by design.

## AI Endpoints

| Endpoint | Method | Used by |
|---|---|---|
| `https://snutils.com/api/extension/ai/sidekick` | `POST` | Sidekick AI |
| `https://snutils.com/api/extension/ai/generate` | `POST` | AI Command Builder |
| `https://snutils.com/api/extension/ai/build` | `POST` | Standalone AI Builder: linked commands, automations and switches |

All three require a valid `Authorization: Bearer <token>` header, are served over TLS, stream their responses as Server-Sent Events, and are rate-limited to **50 requests per hour per user**. The standalone Builder also supports a non-streaming JSON response.

## Sidekick AI — Data Sent

When Sidekick AI is enabled (it is **opt-in, off by default**), each request contains the chat messages plus a small **metadata-only** context object describing the current page. **No field values or record data are included.**

The context object can contain:

- **Page type** — `form`, `list`, `flow`, `script_editor`, `workspace`, `record`, or `unknown`.
- **Table name** — e.g. `incident`, when detectable from the page.
- **Field names** — up to 50 field names from the current form or list. System fields (`sys_*`, `sysparm_*`) are filtered out. **Names only, never values.**
- **Form view** — the view name (e.g. `Default`).
- **URL path** — the page path (`location.pathname`), so the assistant knows which page you're on.
- **Instance subdomain** — the first label of the hostname (e.g. `dev12345` from `dev12345.service-now.com`), so the assistant can distinguish between instances. The full hostname is not sent.

### Sample Sidekick AI request payload

```
{
  "messages": [
    {
      "role": "user",
      "content": "Write a GlideRecord query for open incidents assigned to me"
    }
  ],
  "context": {
    "pageType": "form",
    "tableName": "incident",
    "fieldNames": [
      "number",
      "short_description",
      "state",
      "assigned_to",
      "priority"
    ],
    "formView": "Default",
    "urlPath": "/incident.do",
    "hostname": "dev12345",
    "tier": "metadata"
  },
  "model": "claude-sonnet-5-5"
}
```

> The `hostname` field carries only the instance subdomain label, not the fully qualified domain. The `tier` is fixed to `metadata` in the current product; a future opt-in "full context" tier would be disabled by default and require explicit consent.

## AI Command Builder — Data Sent

The AI Command Builder generates slash commands and snippets. A request contains:

1. **Your chat prompt** — the text typed in the AI panel.
2. **The contents of the editor form**, if you have started filling it in — for commands: name, hint, description, URL/script, fields, overwrite URL, inline-only flag; for snippets: prefix, name, description, category, context, and the code in the editor. Long fields (script / snippet body) are truncated before sending.
3. **Recent chat turns** (up to the last 10 messages) so follow-ups keep context.
4. **Table field schema** *(command generation only — see below)*.

The full prompt is capped at ~3,900 characters client-side.

### Table field schema enrichment (command generation)

When you generate a **command** whose URL targets a detectable table, the builder asks the LLM to use real field names. To do that it reads the table's **field dictionary** from an open ServiceNow tab — using your existing session and permissions — and includes a compact schema block in the prompt:

- It queries `sys_dictionary` for the table and its ancestors and sends **field name, label, internal type, and the display flag** — **never any record values.**
- The lookup runs under the logged-in user's own rights (no elevated access) and the result is cached locally per instance for 24 hours.
- If no ServiceNow tab is available, or the lookup is slow, it is skipped — generation continues without it.

> **Warning**
>
> This is the only case where an AI feature reads anything from your instance. It reads **schema metadata** (the list of fields a table has), not data inside any record. No `GlideRecord` values, attachments, or business data are read or sent.

### Sample AI Command Builder request payload

```
{
  "prompt": "TABLE METADATA — incident (live from instance)\nDisplay field: number\nAvailable fields (name [type] label):\n- number [string] Number *display*\n- short_description [string] Short description\n- state [integer] State\n- assignment_group [reference] Assignment group\nWhen generating \"fields\", use ONLY names from the list above.\n\nCURRENT COMMAND IN FORM:\n{\n  \"command\": \"\",\n  \"hint\": \"\",\n  \"description\": \"Search incidents by assignment group\",\n  \"script\": \"\",\n  \"fields\": \"number,short_description\",\n  \"overwrite_url\": \"\",\n  \"inline_only\": false\n}\n\nUSER REQUEST: search incidents by assignment group and show priority",
  "type": "command",
  "stream": true,
  "messages": [
    {
      "role": "user",
      "content": "Create a command to search incidents by assignment group"
    }
  ],
  "model": ""
}
```

> The schema block lists field **names, labels, and types only**. An empty `model` means the server picks the default model.

## What Is Not Collected Automatically

The AI integration does not automatically collect these categories for an AI request. Text you paste into a prompt or enter in the editor is sent with that request and can contain these categories:

- **ServiceNow record data** — no `GlideRecord` values or field values from any record.
- **Cookies, session tokens, or credentials** from your ServiceNow session. (The session token used to read field schema for command generation stays between your browser and your own instance — it is never sent to SN Utils.)
- **Attachments** or file contents.
- **Page DOM** beyond the metadata listed above.
- **Anything passive** — a request is made only when you click Send / Generate.

If you want the AI to reason about a specific value, script, or error message, you paste it into the chat yourself — keeping you in control of exactly what is shared.

## Authentication & Transport

- All requests use **HTTPS / TLS**.
- Requests are authenticated with the user's **Pro access token** as a `Bearer` token. Tokens live in the browser's extension storage and are **never exposed to the ServiceNow page context**.
- The backend validates the token and the request origin before forwarding anything to a provider.

## Standalone AI Builder

The full-page [AI Builder](https://snutils.com/docs/features/ai-builder) uses `POST /api/extension/ai/build`. It is separate from the existing command/snippet side panel, which continues to use `/api/extension/ai/generate`.

Generation sends the prompt, up to 10 previous chat messages, the current draft including code, selected mode/model and supported capabilities. Optional context includes up to 100 installed command names and, when selected, a recent ServiceNow tab's hostname, detected table and surface type. It does not automatically collect record values, page DOM, ServiceNow cookies or session credentials. User-pasted content is included in the prompt or draft; these are not automatically redacted before provider processing.

Opening the page or running `/builder [prompt]` only opens and prefills a chat. Sending with Generate or Enter starts generation. Requests require paid access and enabled AI policy. Saved drafts remain local; applying them saves SN Utils configuration and may activate automations according to their conditions.

This route records operational metadata, including request ID, available account identity, model, outcome, duration and token usage. Its request logs use structural placeholders for prompt/response fields and fixed error codes for failures; they do not store prompt text, conversation, generated code or raw provider exceptions. This exception is specific to `/ai/build`; the other routes retain the logging behavior described below. The same daily 30-day request-log cleanup applies. Provider processing and retention remain governed by the privacy agreement.

Chats, drafts and undo records are stored in the extension's local IndexedDB, scoped to the connected account. Chats expire after 30 days without edits and are capped at 50; undo records expire after 30 days and are capped at 30. Deleting a chat removes its linked undo history. Pending apply recovery keeps the data needed to resume until the operation completes or is dismissed; it is not included in portable backups. Dismiss keeps saved items and, for retained chats, their recorded undo information. Deleting the paused chat or clearing history dismisses the pending apply and keeps installed items. Local deletion does not delete backend logs or provider records.

## LLM Providers & Sub-Processors

The backend routes each request to an LLM provider based on the selected model. Providers currently include **OpenAI**, **Anthropic**, and **Google**. Users may pick a model (or leave it on **Auto**, the recommended default). The list is served by snutils.com, so it can change without an extension update. Current options:

- Auto (server default, currently Gemini 3.8 Flash)
- Gemini 3.8 Flash *(Google)*
- Claude Sonnet 5.5 *(Anthropic)*
- Claude Haiku 5.5 *(Anthropic)*
- GPT-6.1 Sol *(OpenAI)*

The authoritative list of sub-processors, along with their processing locations and retention terms, is maintained in the [Privacy & Data Processing Agreement](https://snutils.com/legal/privacy-agreement).

## Retention & Logging

- **Closing a chat does not delete backend logs.** The browser's chat history and the backend's operational records have separate lifecycles.
- For routes other than the standalone `/ai/build` endpoint, AI request logs can include up to **2,000 characters of the prompt**, **5,000 characters of the response**, and **1,000 characters of an error message**, alongside the feature, model, outcome, duration, token counts, request ID, and available user ID and email. Submitted feedback can also be stored. Short prompts and responses may therefore be retained in full.
- Documentation Q&A also stores the latest user question, capped at **32,768 characters**, plus source, entry point (homepage, docs, website page or extension), selected search scope, language, available page context, message count, and the user ID when available. Multiple requests can retain multiple questions.
- **AI request logs are deleted after 30 days by a daily cleanup.** The cleanup removes request-log records older than 30 days from the live SN Utils database, including stored prompt and response text, errors, feedback, identity and request metrics. This covers Sidekick AI and AI Command Builder request logs. Records can remain until the next daily run, up to an additional 24 hours during normal operation.
- Documentation Q&A question records have a separate lifecycle; no fixed automatic deletion period is currently specified for them. Database backups and records held by AI providers are also separate from the live request-log cleanup.
- These records support troubleshooting and service quality monitoring. Do not submit secrets or customer information that you are not authorized to share. Contact SN Utils before using AI with requirements that also cover backups, provider retention or documentation Q&A records.
- The table field-schema cache (names/labels/types only) lives in the browser's local extension storage with a 24-hour expiry.

## Turning AI Off (Organization & Per-User Controls)

Account owners and admins can disable AI features centrally from the team **Settings** page, without touching any other functionality. This lets a team keep SN Utils Pro while switching off the LLM-backed features to satisfy a security or procurement requirement.

- **Organization default** — one toggle turns AI off (or on) for everyone on the account. This is the default that applies to every licensed user.
- **Per-user override** — each licensed user can be set to **Default** (follow the organization setting), **On**, or **Off**, so you can allow or block individual people regardless of the organization default.

> **Info**
>
> **Enforcement is server-side.** The policy is applied at the SN Utils backend: when AI is disabled for a user, the AI endpoints reject the request, so the control can't be bypassed from the client. The extension additionally hides and disables the AI entry points (Sidekick AI, the AI Command Builder, and documentation Q&A) once it picks up the policy, and the Sidekick AI setting shows that it has been turned off for the organization.

The setting is delivered to the extension on its regular license heartbeat, so a change takes effect the next time the extension checks in. **AI is enabled by default** — accounts that never set a policy behave exactly as before.

## Controls Summary

| Control | Behavior |
|---|---|
| Availability | Pro only; AI code is stripped from the free build |
| Organization AI switch | Admins can disable AI for the whole account from the team Settings page |
| Per-user AI override | Admins can set individual users to Default / On / Off |
| Enforcement | Server-side (endpoints reject blocked requests); extension also hides the entry points |
| Sidekick AI | Opt-in, **off by default** |
| Trigger | Explicit user action only — nothing sent in the background |
| Direct LLM access from extension | **None** — all traffic proxied through `snutils.com` |
| Record data to LLM | Not automatically collected; information entered into prompts is sent |
| Rate limit | 50 requests/hour/user |

## Related

- [Security & Privacy](https://snutils.com/security) — High-level security overview
- [Privacy & Data Processing Agreement](https://snutils.com/legal/privacy-agreement) — Sub-processors, retention, legal terms
- [AI Assistant](https://snutils.com/docs/features/ai-assistant) — Using the AI Command Builder
- [Sidekick AI](https://snutils.com/docs/guide/sidekick/sidekick-ai) — Using the in-page assistant
