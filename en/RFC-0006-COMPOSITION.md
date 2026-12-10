# RFC 0006 — Intentional view composition

| Metadata | Value |
|---|---|
| Identifier | RFC-0006 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0006-COMPOSITION.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0002](RFC-0002-SOM.md), [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0009](RFC-0009-AI-AGENT.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

A controllable composition representation separates probabilistic planning from deterministic application of interface changes.

## 1. Purpose

ICE (proposed name) transforms an agent plan into a validated Composition Tree. The SOM remains immutable. ICL (proposed name) represents composition operations and bindings, not arbitrary code. The plan format is independent of the AI provider.

## 2. Tree and graph

A Composition Tree contains a root View, views, forms and standardized instances. State and data relationships form a separate graph. Identifiers remain stable through compatible changes. An element has only one structural parent; parent cycles are forbidden. Operations target a context, SOM revision and composition revision.

## 3. Proposed operations

| Operation | Effect |
|---|---|
| CREATE | Create a typed instance, linked to an authorized resource if needed |
| COMPOSE / GROUP | Organize instances in a View or Form |
| TRANSFORM / DERIVE | Select a representation or compute typed data |
| CONNECT / SYNCHRONIZE | Connect compatible events and states |
| FILTER / SORT | Apply a bounded data transformation |
| MOVE / RESIZE | Change placement or size constraints through validated CSS |
| REMOVE | Remove an instance, never server data |
| UPDATE | Change authorized instance properties |

Deterministic transformations include selection, filtering, sorting, bounded aggregation and allowed unit conversion. An AI summary is distinguished from source values. Computation must not invent missing observations.

## 4. Candidate plan format

```json
{
  "contextId": "tab-1/site-2",
  "somRevision": "r1",
  "baseCompositionRevision": 3,
  "operations": [
    {"op":"CREATE", "id":"prices", "type":"Chart", "source":"properties", "bindings":{"y":"price"}},
    {"op":"COMPOSE", "parent":"root", "children":["prices"]}
  ]
}
```

This fragment is illustrative; complete chart configuration depends on RFC-0005. The engine checks context and revision agreement, source existence and bound-field compatibility.

## 5. Composition transaction

1. Receive a plan and expected context.
2. Validate schema, operations, references, sources, types, constraints, limits and CSS.
3. Prepare a candidate tree outside the active view; check parentage, bindings and minimum accessibility.
4. Commit atomically or reject the entire plan with diagnostics.
5. Preserve compatible input, selection, zoom and playback state according to RFC-0008.

The plan cannot implicitly trigger a server action. Any operation requiring a business action follows the runtime and authorization path. Stale plans are rejected or reconstructed against the current revision, never blindly applied. Local undo may restore a composition snapshot; it does not undo an executed business action.

## 6. Intelligent relationships

A binding specifies an event source, authorized transformation, target state and value type. Example: `map.selection: GeoRegion → filter(properties, region) → chart.dataset`. Propagation is deterministic and bounded. A map click does not require an AI call. Arbitrary operations, uncontrolled cycles and cross-context bindings are rejected.

## 7. Conformance

ICE-01: two distinct plans for the same SOM; ICE-02: two instances of one resource; ICE-03: a partially invalid plan causes no visible change; ICE-04: compatible state preserved; ICE-05: stale revision or cycle rejected; ICE-06: reactive map/chart filter without AI; ICE-07: REMOVE does not change the server.

## 8. Open decisions

Normative ICL grammar or schema, diffs, advanced operations, layout policies, binding expressions, computation/depth budgets, history and undo. ICE/ICL remain working names.

## 9. Composition and MCP calls

Remote business access uses MCP. A composition plan may reference an MCP-bound SOM possibility but cannot bypass the runtime to invoke a tool. A composition commit is not a distributed transaction with the MCP server. REMOVE does not delete business data, and undoing a view does not compensate for a remote mutation. See [RFC-0012](RFC-0012-MCP.md).

## Alternatives and tradeoffs

A complete plan simplifies global validation; a diff may reduce transfers and preserve identities. The composition tree, atomicity and ICL format remain proposals to evaluate.
