# RFC 0011 — Chromium and reference implementation

| Metadata | Value |
|---|---|
| Identifier | RFC-0011 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0011-CHROMIUM.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0010](RFC-0010-SECURITY.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

A reference implementation should test the contracts without making the specification depend on the experimental browser.

## 1. Objective

Develop an experimental C++ ILPD implementation and test end-to-end navigation in Chromium. The public language requires no site-supplied HTML or JavaScript; CSS remains the styling language. The internal rendering tree is undecided. Unmodified Chromium browsers are not presumed compatible.

## 2. Proposed architecture

| Module | Responsibility |
|---|---|
| language | lexer, parser, AST, validation |
| som | model, types, resources, possibilities |
| network | discovery, transport, SiteContext |
| mcp | client adapter, catalogs and controlled calls |
| search | index of compatible destinations |
| agent | intent understanding, provider, planning |
| composition | ICE, ICL, transactional validation |
| style | CSS integration, cascade, validation |
| runtime | state, events, forms, actions |
| rendering | primitives and accessibility |
| security | policies and mediation |
| browser | Chromium integration |
| tests | fixtures and conformance tests |
| examples | two demonstration ILPD sites |

This module layout is a proposal. C++ is confirmed for the reference implementation, with CLion support. The standalone core must be testable independently of Chromium. C++ standard, standalone build system, dependencies and Chromium revision remain open. Chromium integration must follow its build system and conventions rather than impose CMake on its repository.

## 3. Two integration strategies to compare

| Strategy | Benefit | Difficulty |
|---|---|---|
| A: native ILPD nodes adapted to Blink | direct rendering-model control | deep engine changes, maintenance and CSS |
| B: internal technical tree compatible with Blink | potential reuse of layout, CSS and accessibility | mapping the Composition Tree and isolating internal structures |

Neither strategy requires the site to publish HTML. Strategy B may use an internal technical DOM; this remains an implementation question, not a public API or accepted choice. Skia supplies drawing capabilities, not a complete layout/accessibility engine. A comparative prototype should measure CSS, interactions, rendering and maintenance cost.

## 4. Integration points to investigate

ILPD navigation/loading, experimental format recognition, SOM discovery, site boundaries, networking, Blink/style/layout adaptation, media, map surfaces, accessibility, state and privileged confirmation UI. The agent produces plans through a controlled channel; responses are not interpreted as scripts. Specific Chromium files and interfaces depend on the selected revision and code inspection.

## 5. Development plan

| Phase | Demonstration / exit criterion |
|---|---|
| P0 | RFC contracts, examples and fixtures |
| P1 | CLI: parse ILPD, produce SOM and diagnostics |
| P2 | ICE: construct and modify two views; validate transaction |
| P3 | Renderer: six primitives, CSS and multiple instances |
| P4 | Forms, state, authorized actions and deterministic rejection |
| P5 | Real agent: free intent to valid plan without predefined views |
| P6 | Navigation: two compatible servers; reject HTML and aggregation |
| P7 | Chromium: end-to-end navigation and composition demonstration |

These phases follow the foundational plan. The current phase is documentation; coded experimentation requires explicit opening of that stage. Documentary Chromium/CSS research may inform the contracts. Security and accessibility tests accompany development.

## 6. Prototype acceptance criteria

A browser opens a valid SOM site, builds a view from intent, displays multiple standard elements with CSS, generates a form, preserves values through recomposition, executes an authorized action and rejects an out-of-site resource. Two separate sites are reachable by explicit navigation without merging contexts. Model failure, invalid plans and incompatible documents leave a trusted interface. Tests use fictional data and reproducible local services.

## 7. Working references

- [Chromium source](https://chromium.googlesource.com/chromium/src/)
- [Chromium documentation](https://chromium.googlesource.com/chromium/src/+/main/docs/)
- [Blink](https://chromium.googlesource.com/chromium/src/+/main/third_party/blink/)
- [Skia](https://skia.org/)

## 8. Open decisions

Chromium revision, initial platform, rendering architecture, IPC plan format, media/map support, CSS profile, reproducible build, update governance and distribution. These RFCs contain no compiled Chromium or implementation.

## 9. MCP adapter

Provide a browser-controlled MCP client role and an adapter separating SOM/runtime domain concerns from protocol details. The proposed `mcp` module illustrates that responsibility without prescribing the final module layout, C++ SDK, MCP revision or process boundaries. Future demonstration sites expose business capabilities through MCP. Scenarios cover catalogs, schemas, mutations, errors and site isolation; no server or client is implemented here. See [RFC-0012](RFC-0012-MCP.md).

## Alternatives and tradeoffs

Native Blink adaptation and an internal technical tree are compared here. The choice depends on maintenance, CSS, accessibility and isolation guarantees, not on public syntax alone.
