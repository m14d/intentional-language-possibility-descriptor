# RFC 0005 — Standard elements and forms

| Metadata | Value |
|---|---|
| Identifier | RFC-0005 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0005-ELEMENTS.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0002](RFC-0002-SOM.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0008](RFC-0008-RUNTIME.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

Shared element contracts make generated interfaces composable, stylable and accessible without requiring the site to prescribe a fixed view.

## 1. Purpose

All elements are standardized, instantiable, composable, CSS-stylable and accessible. Sites describe capabilities and types; the browser and agent choose instances. A resource may feed zero, one or several instances. Resource and instance identifiers are distinct.

## 2. Proposed common contract

Each Element exposes `id`, `type`, `source?`, `semanticRole?`, `classes`, `state`, `capabilities`, `constraints` and `accessibleName?`. An instance belongs to one context and one position in the Composition Tree; multiple representations of a resource are distinct instances. The runtime validates declared capabilities against engine support. Events and values are typed.

## 3. Multimodal presentation

| Type / selector | Expected data | Proposed states / interactions |
|---|---|---|
| Image / image | referenced image, dimensions, text alternative | loading, ready, error, zoom, region selection |
| Video / video | stream or file, duration if known, captions | play, pause, seek, ended, time, interval |
| Audio / audio | stream or file, duration if known, transcript | play, pause, seek, volume, interval |
| Chart / chart | typed numeric series, axes, units, labels | selection, zoom, filter, period |
| Text / text | structured text, language, provenance | selection, reading, authorized editing |
| Map / map | coordinates, geometries, projection, authorized background | pan, zoom, marker, region selection |

The six primitives are independent and may coexist, repeat, overlap or synchronize. Audio may operate without a permanent visual surface, with accessible controls. Charts must not falsify values or hide units; maps must not invent coordinates. Unavailable streams have explicit error states.

## 4. Standard interaction

| Type / selector | Value or role |
|---|---|
| Input / input | typed entry: text, number, email, secret, etc. |
| TextArea / textarea | multiline text |
| Select / select | value or set of values from a list |
| Checkbox / checkbox | boolean or set of choices |
| Radio / radio | exclusive choice within a group |
| Button / button | authorized action or local event |
| Slider / slider | bounded number or interval |
| Switch / switch | boolean |
| DatePicker / datepicker | date |
| TimePicker / timepicker | time |
| FilePicker / filepicker | user-selected file |
| Label / label | label and control association |

Common states: enabled/disabled, focus, required, valid/invalid, pending. The control does not alter the business parameter's type or constraints. Controls may operate outside forms for filtering, zoom or selection. Multimodal primitives may emit typed input values when the capability is supported.

## 5. Composition

`View` (`view`) contains elements or other views. `Form` (`form`) groups input state with an action or local operation. Containers have zero or more children. Nested forms with ambiguous submission are rejected in the proposed initial profile. A view may contain several independent forms. Labels associate with controls independently of visual layout.

## 6. Accessibility and CSS contract

Keyboard navigation, predictable focus, accessible names, roles, states, validation messages and media alternatives are required where applicable. Players expose accessible controls. A per-element CSS property matrix will be provided (RFC-0007). Chart, map and media pseudo-elements are not yet standardized.

## 7. Tests

EL-01: show each presentation primitive independently; EL-02: combine all six and two Charts using the same source; EL-03: synchronize Map selection with a Chart; EL-04: generate compatible form controls and recompose without losing input; EL-05: keyboard, focus and accessible names; EL-06: media errors and unavailable resources; EL-07: styles by type, class and state.

## 8. Open questions

Complete event contracts, media formats, charts and maps, stylable sub-elements, tables and lists (Text/View compositions or future primitives), advanced controls and multimodal selection capabilities.

## 9. MCP sources

Business data for elements comes from MCP capabilities validated by the runtime ([RFC-0012](RFC-0012-MCP.md)). An MCP response does not directly create an element or permission. Returned media URIs are checked before loading; transport remains to be specified. Local controls and events retain contracts independent of MCP.

## Alternatives and tradeoffs

A small set of composable primitives reduces the number of contracts; specialized controls may improve particular use cases. Any additional primitive must justify its semantics and accessibility requirements.
