# ILPD — Accepted principles

[Français](../fr/DECISIONS.md)

This document states the project baseline. It is not a change history and does not ratify experimental RFC details. Identifiers support cross-document references.

| ID | Principle | RFC |
|---|---|---|
| D-001 | Language name: ILPD — Intentional Language Possibility Descriptor. | 0001 |
| D-002 | ILPD describes a space of possibilities; intent drives the interface rather than a prescribed HTML page. | 0001, 0003 |
| D-003 | The SOM describes resources, types, meaning, relationships, possibilities, actions, constraints, permissions, capabilities and provenance without prescribing layout. | 0002 |
| D-004 | The agent may create new views, elements, forms, associations and interactions; filter, sort, group, transform and derive data; and modify CSS. | 0006, 0009 |
| D-005 | Useful state survives compatible restructuring; migration rules remain open. | 0006, 0008 |
| D-006 | The user visits a site; the agent cannot freely aggregate resources from different sites. | 0004, 0010 |
| D-007 | A site change is new navigation. The browser technically enforces isolation independently of model instructions. | 0004, 0010 |
| D-008 | Retain address bar, search, navigation, history, bookmarks, tabs, cache, downloads and refresh. | 0004 |
| D-009 | Search offers only SOM-compatible sites; verification and freshness remain to be defined. | 0004 |
| D-010 | Reuse HTTP, HTTPS, DNS and TLS. | 0004, 0012 |
| D-011 | Presentation: Image, Video, Audio, Chart, Text, Map, independent, repeatable, composable, able to overlap and synchronize. | 0005 |
| D-012 | Interaction: Input, TextArea, Select, Checkbox, Radio, Button, Slider, Switch, DatePicker, TimePicker, FilePicker, Label. Composition: View and Form. Presentation elements may also provide interactions. | 0005 |
| D-013 | CSS is retained and elements can be targeted directly. Profile, cascade and sub-elements remain open. | 0007 |
| D-014 | JavaScript is not required for an ILPD application. Internal browser structure is a separate question. | 0003, 0011 |
| D-015 | The runtime deterministically handles events, state, relationships, binding, forms, validation, actions, permissions, synchronization and lifecycle. Validation never relies solely on AI. | 0008 |
| D-016 | AI cannot execute arbitrary code or bypass SOM constraints or permissions. | 0006, 0009, 0010 |
| D-017 | Chromium is the experimental browser and C++ the reference language; CLion must be supported. | 0011 |
| D-018 | Specification and domain core remain independent of Chromium and infrastructure. Modular architecture; hexagonal design, DDD and CQRS where useful. | 0011 |
| D-019 | The current phase is design; development will be explicitly opened. Design discussions use French. | 0011 |
| D-020 | Discuss major choices; separate principles from proposals; maintain consistency, rationale, alternatives, examples and conformance. Syntaxes are not final. | 0001 |
| D-021 | Use MUST, MUST NOT, SHOULD, SHOULD NOT and MAY according to RFC 2119/8174 without conflating strength and adoption. | 0001 |
| D-022 | Aim for a public, open-source, international project with contributions and possible standardization. The target personal repository is m14d/intentional-language-possibility-descriptor. Prose is under CC BY 4.0; examples, configuration and tooling are under MIT. See LICENSE.md and CONTRIBUTING.md. | 0001 |
| D-023 | Organize the corpus under fr/ and en/, with an English root README directing readers. | 0001 |
| D-024 | Remote business capabilities are exposed through MCP servers under browser/runtime control. The SOM retains semantics; the MCP profile remains open. | 0012 |
| D-025 | Both languages contain the same complete corpus: matching files, sections, examples, requirements, decisions and questions. | 0001 |

## Open choices

ICE/ICL and their operations; grammar and serialization; complete SOM schema; snapshots and transactions; exact site boundaries and delegation; MCP profile/version/transport, bootstrap, mapping, extensions and server count; CSS cascade/extensions; AI provider; technical DOM, SDK, build and processes; future collective governance and standardization process. See [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## Cross-cutting criteria

- Two distinct views can use the same SOM without changing its business rules.
- A plan from site B cannot access site A's resources or permissions.
- Recomposition preserves compatible input; invalid input does not trigger an action.
- Each primitive can be instantiated and styled; interactions can be typed and bound.
- A business flow uses MCP without required site scripting or arbitrary execution.

These criteria do not settle open formats, limits or algorithms and are not executed tests.
