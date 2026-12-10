# RFC 0001 — Foundations of the intentional Web

| Metadata | Value |
|---|---|
| Identifier | RFC-0001 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0001-ILPD.md) · [RFC index](README.md)

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

Describing a site's possibilities allows different interfaces to be built for different intents while keeping business constraints and security boundaries independent of generation.

## 1. Abstract

ILPD is a declarative language for describing a site's possibilities rather than a predefined interface. The browser interprets them through a Semantic Object Model (SOM). An integrated AI agent builds, adapts and restructures views according to user intent, exclusively within the visited site's context.

Sites publish resources, meaning, actions and constraints. The agent composes interfaces from standardized, composable, interactive elements styled with CSS. The browser validates constructions and executes interactions deterministically.

ILPD requires neither site-supplied HTML nor JavaScript. CSS remains the presentation language. Chromium is the experimental target; compatibility with unmodified browsers is not established.

## 2. Motivation and principles

Traditional interfaces are mainly designed by publishers. ILPD assigns the site responsibility for what is possible, the user responsibility for intent, the agent responsibility for representation and the browser responsibility for validity.

1. Semantic description is independent of presentation.
2. User intent drives view construction and restructuring.
3. Primitives are standardized, reusable and composable.
4. CSS styles standardized elements.
5. Navigation remains site-based; the agent cannot aggregate across sites.
6. The agent cannot extend permissions or invent site capabilities.
7. Data, business actions and validation do not depend on generated layout.

### 2.1. One site, an experience shaped by each user

> One site, interfaces shaped by each user's intent.

ILPD aims to make a site a space of possibilities that each user can explore and organize around their needs, preferences and usage context. Personalization applies to representations, interactions and user journeys, beyond colors or layout. Users express what they want to accomplish; the agent helps build a suitable interface within the site's boundaries.

With equivalent resources and permissions, two people can therefore use different compositions of the same site. One person can also change their view during a visit: their current needs cannot be reduced to a permanent profile. The site preserves its semantic and business consistency while supporting multiple ways to understand its data and use its possibilities.

On a real estate site, the same properties could, for example, support the following representations:

| Expressed intent | Possible composition |
|---|---|
| “I want to see where the properties are and view their photos.” | A map linked to images and information about each property |
| “I want to compare prices and floor areas.” | A comparison chart and textual values with their units |
| “I want to refine my criteria using the keyboard.” | A form with accessible labels, a consistent navigation order and textual results |

These examples assume that the necessary data and capabilities are available and authorized. Adapting a view does not by itself change source data, its meaning, or the applicable constraints and permissions. A business change remains a declared, controlled action under [RFC-0008](RFC-0008-RUNTIME.md) and [RFC-0012](RFC-0012-MCP.md). Required information and confirmations remain accessible regardless of composition.

This ambition builds on the separation between SOM and presentation; it prescribes no profiling or preference persistence mechanism. Its evaluation follows criteria P2, P4 and P5: produce relevant views for different intents from the same SOM, then adapt the composition without losing useful compatible state. See also flows D3 and D4 in the [visual guide](VISUAL-GUIDE.md).

## 3. Conventions and requirement status

Accepted principles and candidate mechanisms are distinguished in [DECISIONS.md](DECISIONS.md). Requirements in proposed sections remain candidates. Example syntax is not a normative grammar.

## 4. Terminology and responsibilities

| Concept | Responsibility |
|---|---|
| ILPD | Language describing site possibilities |
| SOM | Validated semantics of resources, types, actions, relationships and constraints |
| SiteContext | Isolated context for navigation to a site |
| Agent | Intent understanding and composition planning |
| ICE | Intentional Composition Engine: building/changing views (proposed name) |
| ICL | Intentional Composition Language: internal instruction representation (proposed name) |
| Composition Tree | Tree of presentation, interaction and composition instances |
| CSS | Styling and layout of standardized instances |
| Runtime | State, events, bindings, validation and action execution |
| Renderer | Display and multimodal output |

## 5. Navigation and protocol

### 5.1. Site boundary

The browser MUST support navigation to SOM-compatible sites. Search MUST identify compatible destinations rather than build a composite page from multiple sites.

Once a site is open, the agent MUST NOT collect data or capabilities from other sites. Navigation to another site MUST create an explicit, isolated context change. Search results discover destinations, not data for a visited site's views.

Each tab has an isolated navigation context; session/history sharing rules remain open. An origin (scheme, host, port) is the proposed initial security boundary. Subdomains and CDNs remain undecided; the experimental default rejects out-of-origin resources/actions. A declared external link may offer new navigation without merging contexts.

### 5.2. Transport and discovery (proposal)

ILPD reuses DNS, HTTP(S), TLS and underlying transport. Remote business capabilities are exposed through MCP servers rather than direct application endpoint bindings. MCP replaces neither SOM nor browser controls. SOM conformance is an application requirement, distinct from transport. See [RFC-0012](RFC-0012-MCP.md) for accepted scope and proposed details.

- Experimental discovery: `GET /.well-known/ilpd`.
- Proposed document format: `application/ilpd`; extension `.ilpd`.
- The manifest announces ILPD/SOM version, identity, entry point and capabilities.
- The browser checks version, type and conformance before activation.
- Incompatible responses are rejected for ILPD navigation; no automatic HTML fallback.
- Media, CSS and data responses need not themselves be SOM documents, but MUST be referenced and authorized by the validated context.

MIME type and discovery path are unregistered experimental conventions. Version compatibility, redirects and discovery need further specification.

### 5.3. Browser functions

The target retains the address bar, site search, tabs, history, bookmarks, back/forward navigation, refresh, downloads and cache. History SHOULD distinguish site changes, internal navigation and composition changes so restoration does not mix sites.

## 6. Semantic model (SOM)

The SOM MUST describe at least:

- site identity and version;
- resources and authorized references;
- types, units, cardinalities and data meaning;
- possibilities, actions and parameters;
- resource relationships and constraints;
- references to site CSS.

The SOM imposes neither a view nor layout. Semantic metadata and provenance help choose meaningful representations. The browser maintains a validated SOM distinct from the agent's Composition Tree. Semantic relationships may form a graph rather than a tree.

## 7. Standardized elements

### 7.1. Presentation

| Primitive | Proposed selector | Role |
|---|---|---|
| Image | `image` | images, illustrations, diagrams |
| Video | `video` | video, animation and streams |
| Audio | `audio` | sound, voice, music and streams |
| Chart | `chart` | curves, histograms and data visualization |
| Text | `text` | structured textual information |
| Map | `map` | maps and geographic information |

All six have equal status. Each MUST work independently, repeatedly and with any other primitive. One resource may feed multiple distinct instances. Audio is multimodal and need not maintain a visible representation.

### 7.2. Interaction and forms

| Primitive | Proposed selector | Role |
|---|---|---|
| Input | `input` | simple typed input |
| TextArea | `textarea` | multiline input |
| Select | `select` | single or multiple selection |
| Checkbox | `checkbox` | boolean or multiple choices |
| Radio | `radio` | exclusive choice |
| Button | `button` | action trigger |
| Slider | `slider` | value within an interval |
| Switch | `switch` | on/off |
| DatePicker | `datepicker` | date entry |
| TimePicker | `timepicker` | time entry |
| FilePicker | `filepicker` | explicit file selection |
| Label | `label` | label and accessible control association |

Controls MUST work in forms or independently. Presentation primitives MAY expose selection: image regions, video/audio intervals, chart points/periods, editable text or geographic locations/regions. Such capabilities MUST be explicitly supported by the runtime.

### 7.3. Composition

| Primitive | Proposed selector | Role |
|---|---|---|
| View | `view` | composition container, including nested views |
| Form | `form` | controls, input state and submission |

Composition MUST support nesting, repetition, association, alignment, overlays, synchronization, movement and resizing. A view may be empty or contain one or more elements. The engine imposes size, depth and rendering-cost limits.

### 7.4. Common contract (proposal)

Each instance has a composition-unique identifier, standardized type, source reference where applicable, semantic metadata, state, capabilities, relationships and constraints. It exposes a selector name, classes, stylable states and an accessible representation. Instance identity differs from resource identity.

## 8. Intentional construction

The agent MUST be able to create a view not anticipated by the publisher and change an existing view. It operates on a validated SOM and only the current SiteContext's resources. It has neither arbitrary networking nor arbitrary code execution.

Proposed responsibilities:

| Stage | Input / output |
|---|---|
| Planning | User intent, SOM and current state → candidate composition instructions |
| Validation | Instructions → checked types, sources, permissions and constraints |
| Composition | Validated plan → candidate Composition Tree and compatible state |
| Presentation | Tree, CSS and runtime state → rendering and interactions |

### 8.1. Proposed operations

`CREATE`, `COMPOSE`, `TRANSFORM`, `DERIVE`, `GROUP`, `CONNECT`, `SYNCHRONIZE`, `FILTER`, `SORT`, `MOVE`, `RESIZE`, `REMOVE`, `UPDATE`.

These operate on representation and derived data; REMOVE does not delete a server resource. Business-action execution follows a separate contract. Plans MUST be validated before application; failure retains the last valid composition.

The agent MAY derive a chart from temporal/numeric values, a map from coordinates or a textual summary from available resources. Deterministic calculations execute in the engine; generated summaries are labeled. The agent MUST NOT present invented information as site data.

### 8.2. State and interaction

The runtime MUST preserve relevant state during compatible recomposition: input, selection, filters, media playback, zoom and position. It handles data binding and event propagation without systematically invoking AI. Relationships are typed, validated and bounded to prevent uncontrolled cycles.

## 9. CSS: styling and layout

CSS is retained. ILPD MUST NOT require a proprietary cosmetic language. Standard elements MUST be individually stylable by class, ID, type and state. Composition and styles are separate from the SOM.

The proposed initial profile covers colors, typography, sizes, margins, spacing, borders, backgrounds, Flexbox/Grid, positioning, visibility, media queries, variables and common states. Animations, transitions and advanced properties may be extended progressively. Supported properties must be documented and tested.

Proposed normal-declaration origins, from lowest to highest priority: browser, site, agent, user. Exact cascade semantics—including `!important`, layers and specificity—remain open. CSS cannot bypass security, accessibility or mandatory constraints.

```css
:root { --accent: #2563eb; --radius: 8px; }
view { display: grid; gap: 12px; padding: 16px; }
chart, map, image, video { border-radius: var(--radius); }
text { font-size: 16px; line-height: 1.5; }
input, select, textarea { padding: 12px; border: 1px solid #888; }
button { background: var(--accent); color: white; }
input:invalid { border-color: #dc2626; }
@media (prefers-color-scheme: dark) {
  view { background: #111827; color: white; }
}
```

Chart/map/player sub-elements—axes, series, legends, markers, controls—need standardization. Selectors such as `chart::axis` and `map::marker` are possible extensions, not existing CSS features.

The engine MUST control CSS-initiated resource loading and prevent out-of-context access, exfiltration and concealment of mandatory security information/controls.

## 10. Business actions and forms

An action possibility MUST declare its identifier, description, typed parameters, constraints, result and authorized execution mechanism. Types may include String, Integer, Decimal, Boolean, Enum, Date, Time, Email, Password, Money, Area, GeoPoint, File and Collection.

The agent chooses controls from parameter semantics and context without changing validation rules. Bounded Money may appear as numeric input or a slider. The control is not the data; multiple controls may share typed state.

The runtime MUST check types, units, values, constraints and permissions before submission. The server MUST perform its own business validation and authorization. Sensitive or significant-effect operations MUST use trusted confirmation independent of potentially deceptive generated UI. Secrets are not sent to the agent by default; file selection remains explicit.

## 11. Example ILPD document (illustrative syntax)

```rust
application RealEstate {
    stylesheet: "/site.css"
    mcp_server: "https://immo.example/mcp"

    entity Property {
        id: UUID
        title: String
        price: Money<EUR>
        surface: Area<M2>
        location: GeoPoint
        photos: Collection<Image>
        description: Text
    }

    possibility SearchProperties {
        description: "Search for real estate"
        parameters {
            budget: Money<EUR> { min: 50000, max: 1000000, required: true }
            location: GeoPoint
            garden: Boolean
        }
        action {
            protocol: MCP
            tool: "search_properties"
            returns: Collection<Property>
        }
    }
}
```

An intent such as “Find houses and show their location and price” could generate a form, map, images and text. “Compare prices per square metre” could replace part of the composition with a chart derived from price and area, without leaving the site or losing search criteria.

No view is declared. Syntax and type identifiers are illustrative. `mcp_server`, `protocol` and `tool` express a candidate binding: MCP is accepted, these grammar details are not. The browser checks destination, catalog, schemas and permissions before any call. The MCP server retains its own business validation.

## 12. Security and accessibility

- SOM and resources are untrusted even when structurally valid. Site content cannot override browser instructions or permissions.
- The agent receives bounded context access; the engine independently enforces authorization. Networking, redirects, CSS and media are controlled.
- Sensitive data is minimized before remote-model calls; provider choice and privacy rules remain open.
- Composition instructions are never arbitrary executable code. Validation covers types, references, resource limits and authorized actions.
- Controls/media expose accessible semantics: labels, keyboard navigation, focus, text alternatives, captions or transcripts where available.
- Ambiguous or impossible requests are reported; nonexistent possibilities are not invented.
- The runtime provides usable fallback when the agent is unavailable and preserves the last valid composition where possible.

## 13. Proposed software architecture

| Module | Responsibility |
|---|---|
| language | lexer, parser, validator |
| som | types, resources, possibilities, relationships |
| network | transport, discovery, SiteContext, protocol |
| search | compatible-site indexing and search |
| agent | intent resolution, planning, model providers |
| composition | ICE, ICL, element factory, view composition, validation |
| style | CSS integration, cascade, validation |
| runtime | state, events, binding, forms, actions |
| rendering | six presentation primitives and controls |
| security | isolation, permissions, resource policy |
| browser | Chromium integration |
| tests | unit, integration, conformance, security |
| examples | demonstration sites |
| rfc | project specifications |

C++ is confirmed for the reference implementation and CLion must be supported. Chromium is the experimental browser. C++ standard, build system, model API and libraries remain open.

Blink's style/layout engine is closely tied to document structures. Reusing CSS without conventional HTML requires feasibility work. Compare native Blink adaptation for ILPD nodes with an internal rendering tree adapted to Blink without exposing HTML documents to sites. The choice is open; an internal technical DOM is separate from public ILPD syntax.

## 14. Experimental plan and acceptance criteria

| Stage | Verifiable outcome |
|---|---|
| P0 — Specification | Formal SOM, types, primitives and composition contracts |
| P1 — Standalone model | Parse a test document, reject invalid input, produce SOM |
| P2 — Composition | Two views from the same SOM, including a repeated primitive |
| P3 — Rendering/CSS | Display six primitives, multiple instances and applied/modified CSS |
| P4 — Interaction | Generate an action form, validate input, preserve state during recomposition |
| P5 — Agent | Validate a plan for new intent without a predefined-view catalog |
| P6 — Navigation | Discover two compatible sites, visit one, reject incompatible sites and aggregation |
| P7 — Chromium | Integrate ILPD loading/rendering in an experimental Chromium browser |

This is proposed ordering, not a deadline or feasibility guarantee. Security/accessibility tests accompany each stage. A simulated agent may initially test contracts; final P5 validation requires a real agent.

## 15. Open questions and further specification

| Topic | Required decision |
|---|---|
| ILPD grammar | formal syntax, types, versioning, errors |
| SOM | normative schema, relationships, resources, provenance, constraints |
| Protocol | discovery, site search, MCP profile, bootstrap, versions, responses, redirects |
| Site boundary | origins, subdomains, CDNs, external navigation |
| Primitives | contracts, states, events, stylable parts |
| CSS | supported profile, cascade, extensions, Blink integration |
| ICL / ICE | plan representation, operations, validation, composition transactions |
| Runtime | state, synchronization, forms, actions, confirmations |
| AI | provider, context, privacy, fallback, performance |
| Chromium | native strategy, build, isolation, rendering, accessibility |

## 16. Outside this foundational RFC's scope

Complete grammar, Chromium implementation details, authentication, complex transactions, public standards and cross-browser interoperability need dedicated work. The project does not target cross-site content aggregation or automatic HTML-to-SOM conversion. No new transport protocol is required.

## 17. Foundational decisions

- Name: ILPD — Intentional Language Possibility Descriptor.
- Experimental browser: Chromium.
- Model: SOM and agent composition driven by user intent.
- Navigation: one SOM-compatible site context at a time; no cross-site aggregation.
- Presentation: Image, Video, Audio, Chart, Text, Map; independent, combinable instances.
- Interaction: standardized controls/forms within views and multimodal primitives.
- Styling: CSS for standard elements.
- Business access: MCP servers under browser/runtime control.
- The agent constructs/restructures the interface; conventional HTML does not prescribe it.

Secondary technical names, syntax, network conventions, proposed cascade and prototype order remain to be ratified.

> The site describes possibilities. The user expresses intent. The agent composes the view. CSS styles it. The browser guarantees its validity.

## Alternatives and tradeoffs

Fixed pages simplify rendering but do not satisfy intentional construction. General source aggregation violates site boundaries. Neither alternative meets the chosen objectives.
