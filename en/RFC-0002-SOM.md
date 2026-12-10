# RFC 0002 — Semantic Object Model

| Metadata | Value |
|---|---|
| Identifier | RFC-0002 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0002-SOM.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0003](RFC-0003-LANGUAGE.md), [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0010](RFC-0010-SECURITY.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

A shared semantic model keeps types, permissions and data meaning independent of a widget or AI provider.

## 1. Purpose

The SOM is the semantic contract between a site, the browser and its agent. It describes resources, their meaning and business possibilities, never their visual layout. The browser produces a validated SOM from the ILPD document (RFC-0003). The site remains the source of truth; a composition plan cannot modify the SOM.

## 2. Proposed abstract model

| Object | Minimum fields |
|---|---|
| SiteDescriptor | identifier, origin, model version, name, descriptions, entry point, declared styles |
| EntityType | identifier, named fields, types, units, constraints, relationships |
| Resource | identifier, result type, description, authorized source, freshness policy, provenance |
| Possibility | identifier, description, parameters, result, action or resource reference, constraints |
| Relationship | source, target, cardinality, meaning, direction |
| Constraint | target, typed rule, mandatory status, message |
| Identity | name, declared logo, editorial metadata and reference style |

The model is a reference graph, not necessarily a tree. Types and resources have stable identifiers within the site. View instances have separate identifiers. Every reference must resolve or be rejected; resolution grants no network permission.

## 3. Types and semantics

Proposed initial types: String, Boolean, Integer, Decimal, UUID, Date, Time, DateTime, Email, Password, Money<Currency>, Area<Unit>, GeoPoint, File, Image, Video, Audio, Enum, Record and Collection<T>. An optional reference differs from a null value. Constraints apply to values, not to the chosen widget. Money requires a currency; Area requires a unit; GeoPoint requires an explicit coordinate system (WGS84 is proposed for the initial profile). A time series specifies its unit, time zone or offset, and validity period. Missing values are not zero.

Fields may declare a description, semantic role, cardinality, precision, unit and sensitivity. Authorized unit conversions are typed. The browser distinguishes source data, engine-derived data and agent-generated summaries.

## 4. Invariants and validation

The browser MUST check identifier uniqueness, reference integrity, type compatibility, cardinalities, bounds and authorization. Semantic cycles may be legitimate; unbounded expansion or computation cycles are rejected. A resource can only resolve within the active SiteContext (RFC-0004 and RFC-0010). Site descriptions are untrusted data, never privileged instructions. Actions require runtime validation (RFC-0008).

The SOM is published as an immutable snapshot with a revision. A refresh invalidates incompatible plans; compatible state may survive. A validation error must not activate a partially valid model. This snapshot mechanism remains a candidate design.

## 5. Abstract example (illustrative JSON, not a wire format)

```json
{
  "site": "https://immo.example",
  "revision": "r1",
  "mcpServers": [{"id":"business", "url":"https://immo.example/mcp"}],
  "resources": [{"id":"properties", "type":"Collection<Property>", "binding":{"server":"business", "resourceUri":"https://immo.example/data/properties"}}],
  "entities": [{"id":"Property", "fields": {"price":"Money<EUR>", "surface":"Area<M2>", "location":"GeoPoint"}}],
  "possibilities": [{"id":"search", "parameters":{"budget":"Money<EUR>"}, "returns":"Collection<Property>", "binding":{"server":"business", "tool":"search_properties"}}]
}
```

This fragment is deliberately incomplete: field definitions, MCP schemas and mapping rules still need to be supplied. Bindings are illustrative. `resourceUri` identifies a resource resolved by the authorized MCP client, not permission for a direct GET. A possibility must bind to an authorized server capability; discovery and authorization are distinct. See [RFC-0012](RFC-0012-MCP.md).

## 6. Conformance tests

- SOM-01: accept a model with consistent entities and references.
- SOM-02: reject a duplicate identifier, unknown reference or incompatible type.
- SOM-03: preserve units and provenance in a price/area calculation; report zero area.
- SOM-04: generate two compositions from the same SOM without mutating it.
- SOM-05: reject an out-of-context network reference even in a syntactically valid document.

## 7. Open questions

Canonical serialization schema, semantic-role vocabulary, type extensions, pagination and streaming, incremental refresh, formal constraints and identifier versioning. The JSON example does not prescribe a normative serialization.

## 8. MCP binding

Remote business sources and actions bind to MCP capabilities. The SOM retains units, constraints, relationships, permissions and provenance. Server/tool/resource mappings, JSON Schema–SOM compatibility rules and changing catalogs remain to be formalized. A valid MCP catalog does not validate a SOM or authorize its tools.

SOM-06 (candidate): reject a binding to a missing or incompatible tool. SOM-07 (candidate): preserve business types and provenance when integrating a validated MCP result.

## Alternatives and tradeoffs

Deriving the entire SOM from the MCP catalog would reduce duplication but leave units, relationships and constraints implicit. An explicit model supports validation at the cost of maintaining a mapping.
