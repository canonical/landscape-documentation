---
myst:
  html_meta:
    description: "Landscape Debarchive REST API reference."
---

(reference-api-debarchive)=
# Debarchive API

The endpoints available here are related to repository management and are available only on self-hosted deployments.

In the request examples, replace `landscape.example.com` with your Landscape Server hostname.

```{raw} html
<style>
  /* Neutralize Furo's TOC-error injection — Scalar may portal content outside
     #scalar-app (modals, tooltips, expanded operations), so this is page-scoped.
     Furo applies two things to .contents: an error :before pseudo, plus a red
     background and color on the element itself. Override both, leave the rest
     of Scalar's styling intact. */
  .contents:before,
  .contents:after { content: none !important; display: none !important; }
  .contents {
    background: transparent !important;
    color: inherit !important;
  }

  /* Bridge Furo's CSS variables into Scalar's namespace. Scalar inherits
     Furo's fonts and colors, including dark-mode toggling via body[data-theme]. */
  #scalar-app {
    --scalar-font: var(--font-stack);
    --scalar-font-code: var(--font-stack--monospace);
    --scalar-color-1: var(--color-foreground-primary);
    --scalar-color-2: var(--color-foreground-muted);
    --scalar-color-3: var(--color-foreground-secondary);
    --scalar-color-accent: var(--color-brand-content);
    --scalar-background-1: var(--color-background-primary);
    --scalar-background-2: var(--color-background-secondary);
    --scalar-background-3: var(--color-background-hover);
    --scalar-background-accent: var(--color-api-background);
    --scalar-border-color: var(--color-background-border);
  }
</style>
<div id="scalar-app"></div>
<!-- Pinned so Scalar updates can't silently change the color overrides below; retest contrast when you update it. -->
<script src="https://cdn.jsdelivr.net/npm/@scalar/api-reference@1.87.1"></script>
<script>
  Scalar.createApiReference('#scalar-app', {
    url: '../../../_static/openapi-with-examples.yaml',
    theme: 'default',
    servers: [
      { url: 'https://landscape.example.com/debarchive', description: 'Self-hosted' },
    ],
    withDefaultFonts: false,
    showSidebar: false,
    hideClientButton: true,
    hideSearch: true,
    hideModels: true,
    hideTestRequestButton: true,
    documentDownloadType: 'yaml',
    agent: {
      disabled: true,
    },
  });
</script>
```

```{raw} html
<style>
  /* Accessibility overrides for the Scalar embed (WCAG 1.4.3 and 1.4.1).
     Scalar sets .light-mode or .dark-mode on the page body and always renders
     request examples in a .dark-mode card. Its defaults are in CSS cascade
     layers, so these unlayered rules take precedence. */

  /* HTTP method labels and code literals: at least 4.5:1 on #ffffff and #f2f2f2 */
  .light-mode {
    --scalar-color-green: #0e7a20;
    --scalar-color-red: #c7162b;
    --scalar-color-yellow: #8f5c00;
    --scalar-color-orange: #a84400;
  }

  /* DELETE method labels: at least 4.5:1 on Scalar's dark backgrounds */
  .dark-mode {
    --scalar-color-red: #ff6b6b;
  }

  /* Links in descriptions use the body text color, so the underline must be clearly visible */
  #scalar-app .markdown a {
    text-decoration-color: currentColor;
  }

  /* The operation links in each endpoint list use the body text color and have no other cue */
  #scalar-app a.endpoint .endpoint-path {
    text-decoration: underline;
    text-underline-offset: 2px;
  }
</style>
```
