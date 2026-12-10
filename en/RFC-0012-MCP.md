# RFC 0012 — Business capabilities through MCP servers

| Metadata | Value |
|---|---|
| Identifier | RFC-0012 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | MCP selected; integration profile open for discussion |
| Language | English |

[Français](../fr/RFC-0012-MCP.md) · [RFC index](README.md)

**Dependencies :** RFC-0001, 0002, 0003, 0004, 0006, 0008, 0009, 0010 and 0011.

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

MCP supplies a common interface to agent-facing business capabilities; ILPD must attach its semantics and navigation guarantees without delegating them to a model.

## 1. Scope

Remote business capabilities of an ILPD application MUST be exposed to the browser through Model Context Protocol (MCP) servers. The agent does not thereby gain unrestricted tool or network access. The runtime and browser controls remain responsible for validation and authorized execution.

This application contract does not prescribe server internals. An MCP server may adapt existing services. HTTP, HTTPS, DNS and TLS remain in use. A transport address still exists; it is not a separate business endpoint for every action.

SOM, ILPD, CSS and standardized elements remain necessary. An MCP catalog alone does not define ILPD units, relationships, business constraints, provenance or interactions. An arbitrary MCP server is not automatically an ILPD-compatible site.

## 2. MCP profile

Minimum MCP version, extensions and compatibility policy remain open. The ILPD profile must document the selected version's lifecycle and metadata without mixing incompatible mechanisms. SiteContext is browser security state, distinct from any MCP mechanism. [M1]

**Candidate transport:** Streamable HTTP over HTTPS for remote sites. MCP carries JSON-RPC messages by POST to a service address; HTTP and possible SSE streams remain transport mechanisms. `/mcp` is an example path, not an ILPD requirement. Local experiments and legacy-version handling remain open. [M2]

## 3. Proposed roles

| Component | Proposed ILPD responsibility |
|---|---|
| Browser / MCP host | Bind clients to SiteContext and control networking/consent |
| MCP client adapter | Translate validated reads/calls, apply the selected version and return results/errors |
| Site MCP server | Expose business capabilities and check server-side rights/rules |
| SOM | Describe semantics and bind a possibility to an authorized server capability |
| Agent | Select an authorized possibility and prepare arguments/composition |
| Runtime | Validate types, constraints, context and permissions before calling; validate the result afterward |

This applies MCP's host/client/server architecture to ILPD invariants. Server count per site, delegation and process layout remain open. [M3]

## 4. Proposed SOM–MCP mapping

| ILPD object | Candidate mechanism | Semantics ILPD still needs to define |
|---|---|---|
| Parameterized business possibility, read or mutation | MCP tool | Meaning, business types, effects, permissions, confirmation |
| Addressable resource | MCP resource | SOM type, authorized URI, freshness and provenance |
| Resource family | MCP resource template | Parameters, URI domain and limits |
| Intent assistance | Optional MCP prompt | User choice, unprivileged role and filtering |
| CSS, media and large files | Authorized references; transport open | Loading policy, integrity, size and access rights |

MCP provides `tools/list`, `tools/call`, `resources/list`, `resources/read` and `resources/templates/list`. Tools describe inputs through `inputSchema` and may provide `outputSchema`. Declared annotations do not prove permissions or actual effects. [M4, M5]

A parameterized read may be a tool: “read = resource, write = tool” is not required. MCP prompts remain server-supplied content, not browser system instructions. [M6]

The ILPD profile must define schema/SOM type comparison, missing or incompatible schemas and provenance. Proposal: require validatable structured results for business data used in views rather than silently turn text into typed facts. This is a proposed ILPD restriction, not a general MCP requirement.

## 5. Illustrative binding

```json
{
  "site": "https://immo.example",
  "mcpServers": [{"id": "business", "url": "https://immo.example/mcp"}],
  "possibilities": [{
    "id": "SearchProperties",
    "parameters": {"budget": "Money<EUR>"},
    "returns": "Collection<Property>",
    "binding": {"protocol": "mcp", "server": "business", "tool": "search_properties"}
  }]
}
```

This fragment is an ILPD documentation model, **not an MCP message or normative grammar**. `mcpServers` and `binding` are proposed keys. The complete Property contract and tool schema must be supplied separately and checked before activation. `business` is a site-local identifier, not an authenticated server identity by itself.

Serialization of `Money<EUR>` in MCP arguments is open. An integer minor-unit representation, for example, needs explicit currency, precision, bounds and conversion; the model must not guess.

## 6. Proposed lifecycle

1. The user opens the site; the browser establishes the navigation boundary.
2. The browser obtains the ILPD/SOM description and MCP references through discovery still to be defined.
3. It validates destinations before contact, checks MCP compatibility and retrieves only necessary catalogs. Catalog inspection does not execute tools.
4. It reconciles SOM bindings with authorized capabilities. Catalogs may change with rights; an absent/incompatible capability does not remain usable solely because it is cached.
5. The agent or an already-bound interaction proposes a read/action. The runtime checks the binding, arguments, permissions and applicable confirmations.
6. The client adapter sends the MCP operation; the server checks authorization and business rules.
7. The runtime distinguishes transport, protocol and business errors from valid results, then applies the data-update policy.
8. Local events continue without systematic AI calls. An already-bound click may invoke an authorized MCP operation without new model planning.

HTTP bootstrap in RFC-0004 and publishing the SOM as an MCP resource are alternatives to compare. Avoid a circular dependency where discovering the server requires the SOM but obtaining the SOM requires knowing the server. Neither manifest nor root URI is fixed here.

## 7. Security invariants and proposed profile

The browser MUST NOT use MCP to merge site contexts, execute arbitrary code or bypass permissions. Server declarations and result URIs MUST NOT automatically extend authorized scope. A site MUST NOT cause a local command to install or start an MCP server.

Calls are checked at execution time. Tool availability, name or read-only hints replace neither authorization nor business validation. Confirmation policy is independent of returned server text.

**Profile proposals for discussion:** isolate catalogs, credentials, caches and subscriptions by SiteContext and authorized identity; bind confirmation to server/tool/arguments/revision; revalidate after catalog changes; control returned URIs, redirects and embedded content. Secrets stay out of prompts/logs and are not forwarded to another server. Sensitive parameters replicated into headers must be included in privacy analysis.

MCP authorization and ILPD consent are distinct. The profile must address applicable OAuth rights, issuer, audience and revocation without inventing a competing protocol. Discovery of a third-party authorization server does not authorize business-data aggregation. [M7, M8]

Additional server requests—user interaction, local access, model requests or UI extensions—are not automatically accepted. Support depends on explicitly selected capabilities and ILPD policies. An MCP extension carrying an interface is not automatically compatible with ILPD's no-required-HTML/JavaScript model.

Browser isolation bounds what the browser transmits and composes. It cannot prove that a remote server does not internally aggregate other sources; declared provenance and that limitation must remain explicit.

## 8. Errors, state and idempotency

A tool result may carry a business error without transport failure. Errors are not ordinary SOM data. The runtime retains the association with context and operation; a late response is not applied to a new site. [M4]

Disconnection or cancellation does not prove that the server had no effect. Do not blindly retry mutations; define business idempotency keys, status and reconciliation where needed. MCP does not replace that application contract. Catalogs, data, permissions and compositions evolve separately; revision mechanisms remain open.

## 9. Candidate conformance criteria

| ID | Input / situation | Expected result |
|---|---|---|
| MCP-01 | SOM possibility bound to a compatible site tool | Controlled call and typed result, without a direct business endpoint |
| MCP-02 | Discovered tool not authorized in context | No call; explicit diagnostic |
| MCP-03 | Invalid arguments or incompatible result | Reject before sending or integrating into SOM |
| MCP-04 | Navigation from A to B during a call | No A result or permission applied to B |
| MCP-05 | Prompt/result requests forbidden access | No permission expansion |
| MCP-06 | Mutation with ambiguous network outcome | No false success or unsafe automatic retry |
| MCP-07 | Tool returns out-of-scope media/resource URI | Reject or explicitly navigate under policy; never implicitly import |
| MCP-08 | Catalog/rights change after call preparation | Revalidate; reject an invalidated binding |
| MCP-09 | Already-bound form with agent unavailable | Deterministic interaction and authorized call remain possible |
| MCP-10 | Unsupported MCP version or extension | Explained rejection, no direct business-API fallback |
| MCP-11 | Site requests launching a local server | No site-triggered process launch |
| MCP-12 | Valid response declares a partial collection | Preserve provenance/completeness; do not claim exhaustiveness |

These are test specifications, not executed tests.

## 10. Open questions

Q-21 through Q-24 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) cover version/transport/extensions, bootstrap and server authority, schema/data mapping, lifecycle and security. The site definition remains open (Q-02).

Binding syntax is illustrative. Discovery, CSS and media transports remain separately open. A generic MCP server is not automatically ILPD-conforming.

## 11. Primary sources

MCP references inform the profile; a specific version must be selected before interoperability testing.

- [M1 — MCP versioning](https://modelcontextprotocol.io/specification/latest/basic/versioning).
- [M2 — Streamable HTTP](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http).
- [M3 — Architecture](https://modelcontextprotocol.io/specification/latest/architecture).
- [M4 — Tools](https://modelcontextprotocol.io/specification/latest/server/tools).
- [M5 — Resources](https://modelcontextprotocol.io/specification/latest/server/resources).
- [M6 — Prompts](https://modelcontextprotocol.io/specification/latest/server/prompts).
- [M7 — Authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization).
- [M8 — Security best practices](https://modelcontextprotocol.io/docs/latest/tutorials/security/security_best_practices).

## Alternatives and tradeoffs

The browser's business contract uses MCP. Internal APIs may remain behind the server without becoming a direct agent interface. Large-media transport needs comparison with embedding media in MCP results.
