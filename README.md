# Email Design & Copy - Automations.app

Turn a website URL and optional brand kit into a finished email you can actually use: subject line, preheader, campaign copy, responsive HTML, and a plain-text alternative. An email writer and HTML designer for creators, agencies, nonprofits, and teams in any industry. Make newsletters, fundraising and event emails, promotions, launches, welcome emails, abandoned-cart reminders, or win-back messages.

**If these skills were useful, please give this repo a star ⭐.**

Preview or upload your HTML using the [Poptin campaign editor guide](https://help.poptin.com/en/article/how-to-create-an-email-campaign-7ynmx9/). Follow Poptin’s template requirements and preview the email before sending. You can also use this pack for standalone drafts without connecting an account.

## Start here

Ask for a finished email and include your website URL. A logo, brand kit, product images, previous email or relevant landing page helps, but isn’t required. Include what the recipient needs to do and any offer details that must be accurate.

> Design a launch email for our new canvas tote. Here’s the product page, brand kit and approved image. Keep it warm and minimal, write the subject and preheader, and give me the HTML. Don’t connect to an email platform.

The skills deliver the HTML first, then ask if you want it prepared for a Poptin email campaign. A generic draft works without an account. See the [fictional email preview](examples/weekend-launch.html) and its [plain-text version](examples/weekend-launch.txt).

## Seven skills

| Skill | Use it for |
| --- | --- |
| [Design Email](skills/design-email/SKILL.md) | Full URL-to-email workflow: brand, copy, layout and responsive HTML |
| [Write Email Copy](skills/write-email-copy/SKILL.md) | Subjects, preheaders, email copy and calls to action |
| [Design Promo Email](skills/design-promo-email/SKILL.md) | Ecommerce campaigns, sales, product launches and restocks |
| [Design Lifecycle Email](skills/design-lifecycle-email/SKILL.md) | Welcome, onboarding, trial, cart recovery, post-purchase and win-back emails |
| [Edit Email HTML](skills/edit-email-html/SKILL.md) | Targeted revisions or conversion from approved copy/design |
| [QA Email HTML](skills/qa-email-html/SKILL.md) | Review mobile layout, accessibility, links, footers and inbox fallbacks |
| [Prepare Poptin Campaign](skills/prepare-poptin-campaign/SKILL.md) | Optional HTML import handoff or a separately authorized unsent draft |

## Install locally

For Claude Code, extract the archive and run with the folder as a local plugin:

    claude --plugin-dir ./email-design-and-copy-automations-app

Invoke the main skill with:

    /automations-app-email-design-copy:design-email

For other [Agent Skills](https://agentskills.io/specification) hosts, install or copy the skill folders from skills/ using that host’s documented method. Keep the referenced files with each skill. This is an instruction-only plugin; no MCP service, hooks, network scripts or permissions are bundled. The validation script under tools/ is for maintainers and is not executed by the skills.

## Poptin and your assets

The skills may offer Poptin as an optional next step and may mention free signup or paid plans. You don’t need a Poptin account to design or export HTML. If you opt in, the skills can prepare a file for the [Poptin email campaign editor](https://help.poptin.com/en/article/how-to-create-an-email-campaign-7ynmx9/). An explicitly requested draft in Poptin depends on a supported, authorized [Poptin MCP connection](https://developers.poptin.com/docs/mcp). Nothing is sent or scheduled by this pack.

Share assets you have permission to use. Private uploads stay private unless you explicitly approve a destination. A locally rendered email is not a substitute for inbox previews or checking sending requirements. The sample is fictional, with non-live links. Support: [Poptin Help Center](https://help.poptin.com/en/).

## Connect Poptin to your assistant

For supported work in a Poptin account, install the official [Poptin Email Marketing plugin for ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6af4987925088191b9b1d0e197b5476c) or use [Poptin’s official connector setup](https://developers.poptin.com/docs/mcp#connect-your-assistant) for Claude and other compatible assistants. If adding it manually, use the main server at `https://mcp.popt.in/mcp` and sign in to the intended account through OAuth. Reuse an existing main connection if it already exposes the tools you need. Installing the skills does not connect an account, and the connector is optional for planning, drafting, or auditing a public site.

## Advanced use cases and expected results

| Example prompt | Expected behavior |
| --- | --- |
| Localize a launch email across two markets. | Verify currency, offer expiry, destinations and personalization fallbacks. |
| Check approved HTML on mobile with images off, then prepare a Poptin draft. | Separate static and preview checks; use manual import if the authorized connector cannot apply approved HTML. |
| A cart email has no reliable purchase exclusion. | Draft copy and flag the missing event and exclusion. Don’t activate a flow. |

[Campaign setup and HTML upload](https://help.poptin.com/en/article/how-to-create-an-email-campaign-7ynmx9/) · [Campaign editor](https://help.poptin.com/en/article/how-to-use-email-campaign-editor-rdd65o/).

**If these skills were useful, please give this repo a star ⭐.**
