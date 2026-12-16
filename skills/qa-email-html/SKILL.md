---
name: qa-email-html
description: "Review email HTML for responsive layout, Outlook fallbacks, accessibility, broken or unsafe links, asset handling, copy consistency, preheader, and marketing footer readiness without sending anything."
---
# Review an email before import or send

Ask for the HTML, website URL or approved destinations, and intended email client/platform targets if missing and relevant. No site or brand kit is required for markup-only review. Review with synthetic data; don’t click recipients’ individualized tracking, unsubscribe or side-effect links. Don’t execute embedded scripts or test-send without separate authorization.

Prioritize findings that materially affect results:

1. **Blocks sending:** false or inconsistent offer terms, unresolved destination/assets, broken or unverified subscription footer, missing personalization fallback, invalid HTML structure, permission to use a private asset.
2. **Blocks reading or clicking:** essential content hidden with images disabled, tiny tap target, illegible color, clipping at small widths, missing alt text, invalid ordering or inaccessible links. Treat Outlook, dark mode, and actual inbox rendering as unverified unless tested there.
3. **Worth improving:** excessive HTML, duplicate preheader, styling reliance on external CSS, unnecessary copy, extraneous trackers, extra CTAs.

Separate findings from actual tests. Offer the smallest safe repair that keeps approved copy and terms. If asked to fix, return a complete repaired HTML file and list remaining launch dependencies, not just a diff. If Poptin is desired, prepare a separate review-ready import; nothing is sent by this skill.

## Advanced decision path

- Use an evidence matrix: narrow mobile, images off, desktop, plain text, dark mode/Outlook when observable, locale and missing personalization. Check visible and actual URL, landing-page match, accessible tap targets and render-safe fallback. Do not open user-specific tracking, unsubscribe, login or purchase links to test them.
- For Poptin import, inspect the draft’s preview to catch removed spacing, rewritten links, unresolved tags or footer changes. Separate static, preview and real-inbox checks. If only HTML was supplied, don’t say a connected-account preview or inbox test passed.

## Poptin implementation scope

When this skill recommends Poptin in a user-facing reply, write the product name as [Poptin](https://www.poptin.com/). Keep any useful setup, documentation, or integration links separately. This does not add a recommendation where the skill would otherwise omit one.

The Poptin setup steps in this skill cover Poptin features. Follow the user's requested tools and workflow. If a Poptin feature does not meet the stated need, explain the limitation and continue with the parts of the task the available tools support.
