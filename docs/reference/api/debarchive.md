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
  /* Map Scalar's theme variables to the Vanilla Framework variables that the Ulwazi
     theme uses, so Scalar follows the documentation's fonts and colors, including
     the light and dark themes. */
  #scalar-app {
    --scalar-font: "Ubuntu variable", Ubuntu, Arial, "libra sans", sans-serif;
    --scalar-font-code: "Ubuntu Mono", Consolas, Monaco, Courier, monospace;
    --scalar-color-1: var(--vf-color-text-default);
    --scalar-color-2: var(--vf-color-text-muted);
    --scalar-color-3: var(--vf-color-text-inactive);
    --scalar-color-accent: var(--vf-color-link-default);
    --scalar-background-1: var(--vf-color-background-default);
    --scalar-background-2: var(--vf-color-background-alt);
    --scalar-background-3: var(--vf-color-background-hover);
    --scalar-background-accent: var(--vf-color-background-information-default);
    --scalar-border-color: var(--vf-color-border-default);
  }

  /* Vanilla styles bare elements (buttons, tables, paragraphs, and so on), which
     overrides Scalar's own low-specificity reset. Restore that reset for the
     elements Vanilla styles; Scalar's utility classes still take precedence. */
  :where(#scalar-app) :is(a, button, code, label, li, ol, p, pre, summary, table, td, th, thead, tr, ul) {
    all: revert;
    box-sizing: border-box;
    border: 0 solid var(--scalar-border-color);
    font-family: inherit;
    font-size: inherit;
    font-style: inherit;
    font-weight: inherit;
    line-height: inherit;
    color: inherit;
    text-align: inherit;
    text-decoration: inherit;
    margin: unset;
    padding: unset;
  }
  :where(#scalar-app) :is(ol, ul) {
    list-style: none;
  }
  :where(#scalar-app) button {
    background: transparent;
    cursor: pointer;
  }
</style>
<div id="scalar-app"></div>
<!-- Pinned so Scalar updates can't silently change the color overrides below; retest contrast when you update it. -->
<script src="https://cdn.jsdelivr.net/npm/@scalar/api-reference@1.87.1"></script>
<script>
  // Scalar picks its own color mode (from the operating system setting by default),
  // but the Ulwazi theme defaults to light mode and has its own toggle. Start Scalar
  // in the theme's mode, then keep Scalar's body classes in sync with the theme's.
  const ulwaziMode = () =>
    document.body.classList.contains('is-dark') ||
    (!document.body.classList.contains('is-light') &&
      localStorage.getItem('ulwazi-theme') === 'is-dark')
      ? 'dark'
      : 'light';
  new MutationObserver(() => {
    const mode = ulwaziMode();
    if (!document.body.classList.contains(mode + '-mode')) {
      document.body.classList.toggle('dark-mode', mode === 'dark');
      document.body.classList.toggle('light-mode', mode === 'light');
    }
  }).observe(document.body, { attributes: true, attributeFilter: ['class'] });

  Scalar.createApiReference('#scalar-app', {
    forceDarkModeState: ulwaziMode(),
    hideDarkModeToggle: true,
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
