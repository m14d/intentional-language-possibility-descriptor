# RFC 0003 — Declarative ILPD language

| Metadata | Value |
|---|---|
| Identifier | RFC-0003 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0003-LANGUAGE.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0002](RFC-0002-SOM.md), [RFC-0004](RFC-0004-PROTOCOL.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

A parseable declarative syntax allows capabilities to be validated before activation, with reproducible diagnostics and no arbitrary code.

## 1. Purpose

ILPD describes a site's SOM. It is neither an HTML document nor an arbitrary scripting language. The site does not prescribe final views. Any computed expressions are restricted and typed; the engine evaluates them, never an interpreter running site-supplied arbitrary code.

## 2. Language front end

Proposed pipeline: Lexer → Parser → AST → symbol and type resolution → semantic validation → immutable SOM. The parser retains source spans for declarations and returns structured diagnostics. Network validation and authorization are separate from syntax validation.

## 3. Working grammar (illustrative EBNF)

```ebnf
Document    = "application", Identifier, "{", { Declaration }, "}" ;
Declaration = Entity | Resource | Possibility | Property ;
Entity      = "entity", Identifier, "{", { Field }, "}" ;
Resource    = "resource", Identifier, "{", { Property }, "}" ;
Possibility = "possibility", Identifier, "{", { Property | Block }, "}" ;
Block       = Identifier, "{", { Field | Property | Block }, "}" ;
Field       = Identifier, ":", Type, [ "{", { Property }, "}" ] ;
Property    = Identifier, ":", Value ;
Type        = Identifier, [ "<", Type, { ",", Type }, ">" ] ;
Value       = String | Number | Boolean | Identifier | List ;
List        = "[", [ Value, { ",", Value } ], "]" ;
```

This grammar is illustrative: Field/Property alternatives must be disambiguated by declaration context. Separators, comments, escapes, literals and encoding remain to be specified. No conforming parser is claimed to exist.

## 4. Document example

```rust
application RealEstate {
    stylesheet: "/site.css"
    mcp_server: "https://immo.example/mcp"
    entity Property {
        price: Money<EUR>
        surface: Area<M2>
        location: GeoPoint
        photos: Collection<Image>
    }
    resource properties {
        mcp_resource: "https://immo.example/data/properties"
        returns: Collection<Property>
    }
    possibility search {
        description: "Search for properties"
        parameters {
            budget: Money<EUR> { min: 50000 required: true }
        }
        action {
            protocol: MCP
            tool: "search_properties"
            returns: Collection<Property>
        }
    }
}
```

This proposed syntax has not been validated by a parser. Typed properties, especially `returns`, will be refined during grammar formalization. `mcp_server`, `mcp_resource`, `protocol` and `tool` are proposed syntax, not standard MCP fields. The MCP client resolves the resource under context controls. Business interaction uses MCP; see [RFC-0012](RFC-0012-MCP.md).

## 5. Design requirements

- Declarations are deterministic, bounded and independent of the natural language used in descriptions.
- Types resolve before activation. No ambiguous implicit currency or unit conversion.
- The network context resolves paths, not the parser. Remote imports are excluded from the proposed initial profile.
- Unknown required fields and unsupported major versions block activation. Optional extensions need a standard treatment.
- Errors identify a code, message, location and affected declaration without exposing secrets.

## 6. Conformance

LANG-01: parse a minimal document into an AST; LANG-02: report a missing brace with its location; LANG-03: reject an unresolved type or symbol; LANG-04: ensure data cannot cause arbitrary execution; LANG-05: test size, depth and malformed-input limits.

## 7. Open decisions

Unambiguous grammar, expression representation, local modules, canonical format, extension policy, proposed UTF-8 encoding, versioning, formatting tools and diagnostics. Positive and negative fixtures will accompany the stabilized grammar.

## Alternatives and tradeoffs

A dedicated syntax can improve business readability; an existing structured representation may simplify tooling. The canonical format and possible equivalent representations remain to be compared.
