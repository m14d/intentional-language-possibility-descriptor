# RFC 0007 — CSS, styling and layout

| Metadata | Value |
|---|---|
| Identifier | RFC-0007 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0007-CSS.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0011](RFC-0011-CHROMIUM.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

Reusing CSS supports styling while requiring a precise profile for semantic elements and generated styles.

## 1. Foundational decision

ILPD retains CSS. Standard elements, including forms and containers, are stylable. No proprietary cosmetic language is required. The site publishes reference styles; the agent may adapt them to context and preferences. The engine computes layout from the Composition Tree and CSS.

## 2. Proposed initial CSS profile

| Area | Candidate features |
|---|---|
| Selection | type, class, ID, descendants, children, :focus, :disabled, :invalid |
| Appearance | colors, backgrounds, borders, rounding, shadows, opacity |
| Text | font, size, weight, line height, alignment, direction |
| Layout | box model, min/max dimensions, padding, margin, gap, Flexbox, Grid, positioning |
| Adaptation | CSS variables, media queries, color scheme, zoom, motion preferences |
| Media | object-fit, aspect-ratio, dimensions, visibility |

The profile does not guarantee complete CSS support. A tested-feature manifest will be established. Properties that have no effect on a primitive are ignored or diagnosed under a rule still to be specified.

## 3. Proposed cascade

For ordinary declarations, increasing priority: browser, site, agent, user. Exact origins, specificity, order, layers and `!important` remain to be standardized with reference to existing CSS. Critical security and accessibility constraints are enforced outside the cascade. Browser chrome and trusted confirmations are not stylable by the site or agent.

```css
:root { --accent: #2563eb; --radius: 8px; }
view.dashboard { display: grid; gap: 12px; grid-template-columns: repeat(2, 1fr); }
chart, map, image, video { border-radius: var(--radius); }
text { line-height: 1.5; }
input:invalid { border-color: #b91c1c; }
button:focus { outline: 2px solid var(--accent); }
@media (max-width: 700px) { view.dashboard { grid-template-columns: 1fr; } }
```

## 4. Standard sub-elements

Chart axes, series and legends, map markers and routes, and media controls need styling. A limited public surface must be defined: pseudo-elements or named internal parts (open choice). `chart::axis` and `map::marker` are possible extensions, not existing standard CSS selectors. Styling must not change a value, unit or meaning.

## 5. Style security

The browser controls `url()`, `@import`, fonts, images, masks and every CSS-initiated request. The initial profile blocks remote `@import` and undeclared or out-of-context URLs. Styling cannot bypass form validation, conceal a native confirmation, simulate privileged security chrome or export sensitive data. Generated CSS is validated before atomic application.

## 6. Blink integration

Two candidates need investigation (RFC-0011): native ILPD nodes adapted to style/layout, or an internal technical tree compatible with Blink without site-supplied HTML. Reusing Blink is not automatic: selection, cascade, layout, painting and accessibility need verification. Public semantics do not depend on the internal choice.

## 7. Tests

CSS-01: type/class/ID selectors on all primitives; CSS-02: responsive Flexbox/Grid; CSS-03: site/agent/user cascade; CSS-04: theme change without state loss; CSS-05: block external URLs and chrome concealment; CSS-06: visible focus, contrast and reduced motion under the selected requirements; CSS-07: independent styling of two Chart instances.

## 8. Open decisions

Precise profile and property matrix, normative cascade, stylable parts, inheritance, media queries, accessibility and resolution algorithm. Design references: W3C CSS specifications for Selectors, Cascade, Flexbox, Grid and Media Queries.

## 9. MCP-referenced resources

MCP business capabilities do not remove CSS loading controls. A URI returned by an MCP server is not automatically authorized in `url()` or `@import`. Style/media transport is separate from business-action binding and remains to be specified in the ILPD–MCP profile; see [RFC-0012](RFC-0012-MCP.md).

## Alternatives and tradeoffs

Mapping agent styles to existing CSS origins or layers limits extensions; a dedicated origin requires specifying its interactions with the entire cascade. No choice is settled.
