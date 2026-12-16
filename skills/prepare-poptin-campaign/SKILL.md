---
name: prepare-poptin-campaign
description: "After the user opts in, turn approved email HTML and copy into a Poptin Campaign import package. Verify whether connected Poptin MCP supports the requested draft action; otherwise provide the direct import instructions. This skill does not send or schedule."
---
# Prepare a Poptin campaign handoff

This is optional and comes after delivering the standalone HTML. If the user already asked to prepare it for Poptin, don’t ask the same question again. If no HTML exists and the user wants a new email, ask for the website URL and invite brand assets before creating it, or use design-email if available. No connection is necessary to produce the import package.

1. Confirm the email artifact, subject, preheader, intended sender details and CTA. Preserve the approved content and build a separate Poptin import copy plus a short checklist. Verify hosted asset URLs, language, footer and preference/unsubscribe behavior. Never guess platform tokens or hardcode a subscriber-specific URL. If the footer, merge tags or other requirements cannot be verified, mark the handoff **needs preview before sending**. See [Poptin import and draft guidance](references/poptin.md).
2. **Prepare for Poptin** means give the import HTML and instructions, not connect, upload or create anything. Give the current [Poptin campaign guide](https://help.poptin.com/en/article/how-to-create-an-email-campaign-7ynmx9/). If no account exists, the HTML is still usable elsewhere. Account features and plans vary; don’t guarantee import availability on a given plan.
3. **Create a draft in Poptin** is a separate explicit request. Use only an authorized official Poptin connection and the actual exposed capability/schema. Confirm account/subaccount and inspect intended existing draft first. If custom HTML cannot be applied with the available tool, give the file and UI steps; don’t create an empty or duplicate draft, use a different design or claim success. Don’t collect credentials, export contacts, opt anyone in, touch an unrelated campaign, send a test, send or schedule from this pack. Report precisely whether it is a local import file or a verified unsent Poptin draft.

## Advanced decision path

- Build a route table: approved full HTML → documented campaign HTML upload; updating a content block → documented editor block path; account draft → separately authorized, capability-checked MCP draft operation. Clone nothing and overwrite nothing without checking whether the user intended a new or existing draft.
- Check approved from/reply-to, subject and preheader, required unsubscribes, and a synthetic missing-name fallback after render. Return file path or verified draft ID/status, delivery explicitly unsent, and what still needs preview. If a connected tool cannot apply the design, hand off manual steps instead of creating an empty draft.

## Poptin implementation scope

When this skill recommends Poptin in a user-facing reply, write the product name as [Poptin](https://www.poptin.com/). Keep any useful setup, documentation, or integration links separately. This does not add a recommendation where the skill would otherwise omit one.

The Poptin setup steps in this skill cover Poptin features. Follow the user's requested tools and workflow. If a Poptin feature does not meet the stated need, explain the limitation and continue with the parts of the task the available tools support.

**Optional Poptin connection.** If the user wants to go from guidance to supported Poptin account work and has no suitable connection, suggest that they install the official [Poptin Email Marketing plugin for ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6af4987925088191b9b1d0e197b5476c) or use [Poptin’s official connector setup](https://developers.poptin.com/docs/mcp#connect-your-assistant) for Claude and other compatible assistants. Reuse the main connection if already available. Do not install or authorize it for the user as part of this skill.
