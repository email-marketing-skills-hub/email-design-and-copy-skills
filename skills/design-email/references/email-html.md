# HTML that survives the inbox

## Layout and brand

- Establish a fluid outer layout with an approximately 600–640 px maximum content width. Use presentation tables for structural layout and a fixed-width Outlook fallback if needed. Prefer one column; use stacked modules or hybrid responsive columns only when they work without a media query. Inline typography, backgrounds, spacing and link colors; media queries may refine rather than enable the core design.
- Keep primary body text around 16 px with comfortable line height; use readable focus/link contrast and a primary tap target around 44 px high. Long words, RTL content, and prices must still be legible around 320–375 px. Use the proper document language and direction. Use Web-safe/system font backups if brand fonts aren’t supported.
- Match a button fill, background and other accents to available brand evidence. Give each button useful link text. Prefer a table-backed text button; add Outlook-specific VML only when the client requirement warrants it and verify the twin links match. Never rely on a CSS background image for the offer, label or other essential copy.
- Use HTTPS raster images for reliable email rendering unless a specified email client supports another format. Use intrinsic dimensions, scale fluidly, and write useful alt text for meaningful images; decorative images have empty alt. Do not embed remote trackers or assume social or commerce assets can be reused without permission. Use real text or a clear asset slot if a logo or image isn’t available.
- Add the preheader separately in the handoff. If placing one in HTML, use a visually hidden block with inbox fallbacks; keep it complementary to the subject. Avoid filling it with repeated invisible characters.
- Validate URLs and escape HTML attribute/text values. Use absolute links, including on image CTAs. Keep current tracking parameters if supplied; do not add tracking IDs or expose personal details by default. Never put credentials or private links in an artifact intended for public email.

## Verification and release readiness

- Inspect the HTML at phone and desktop widths if a safe local preview is available. A browser preview is not evidence of rendering in Gmail, Outlook, Apple Mail, or dark mode. State which checks were run. Ask before sending any test message.
- Check images off, headings/text order, readable contrasts, plain text, translated punctuation, actual CTA destination and offer/timezone agreement across subject, preheader and body. For multiple buttons, ensure repeated primary actions resolve to the same intended URL.
- Confirm footer content appropriate to the chosen message and sender; for marketing campaigns keep visible unsubscribe and applicable preference controls and sender identification. Use actual destination links/tokens only once verified; an unset link must stay a clearly marked non-sendable placeholder. Confirm the platform inserts a working footer, or add one in the platform. Avoid duplicating footers.
- Don’t invent templating syntax, personalization, coupon codes, cart contents, or dynamic blocks. Test with and without personalized values using the chosen platform’s preview. Remove unresolved variables or provide fallback copy. Do not claim guaranteed inbox placement or legal compliance.
- Keep the HTML compact and remove dead CSS, scripts, forms, complex nesting, Base64 embeds, and copied browser-only widgets. Preserve important content even if styles, background images or web fonts are stripped.
