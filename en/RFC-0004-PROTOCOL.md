# RFC 0004 — Protocol, search and site navigation

| Metadata | Value |
|---|---|
| Identifier | RFC-0004 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0004-PROTOCOL.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0002](RFC-0002-SOM.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0011](RFC-0011-CHROMIUM.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

Discovery of MCP capabilities must fit site-based navigation, existing Internet infrastructure and verifiable isolation.

## 1. Fundamental invariant

The browser searches for SOM-compatible destinations, then navigates to the selected site. It MUST NOT aggregate resources from multiple sites. External navigation changes the SiteContext. Search results do not supply data to the visited site's composition.

## 2. Transport and discovery (experimental conventions)

ILPD reuses DNS, HTTP(S) and TLS; the network specification remains independent of Chromium. Remote business capabilities are exposed through MCP servers. The MCP transport profile remains open; Streamable HTTP over HTTPS is proposed in [RFC-0012](RFC-0012-MCP.md). An initial discovery proposal uses `GET /.well-known/ilpd` and `Accept: application/ilpd`. Neither the path nor the MIME type is registered as a standard. Plain HTTP is limited to explicitly configured local experiments; no automatic HTTP downgrade.

The manifest announces identity, compatible versions, entry point, resources and possibly navigation links. A conforming entry document is loaded and validated before activation. A manifest or correct MIME type alone does not establish conformance.

```http
GET /.well-known/ilpd HTTP/1.1
Host: immo.example
Accept: application/ilpd
```

```text
manifest {
    protocol: "ILPD"
    semantic_model: "SOM"
    root: "/ilpd/root"
    mcp_server: "https://immo.example/mcp"
}
```

Illustrative syntax: HTTP bootstrap is a candidate distinct from MCP business capabilities. Publishing the SOM as an MCP resource is another candidate; discovery must avoid a circular dependency. `mcp_server` and `/mcp` are not standardized. Error codes, versions and encodings remain to be specified.

## 3. Navigation state machine

`Idle → Discovering → Loading → Validating → Active`; an error leads to `Rejected` with an explicit reason. A new navigation is prepared independently and replaces the visible context only after validation. No plan execution or active resource loading precedes context validation. An HTML response, unsupported version or invalid manifest causes ILPD rejection, not an HTML fallback.

## 4. Resources and boundaries

The proposed initial boundary is the exact origin (scheme, host, port). The browser controls every URL, including redirects, CSS references, map tiles and media. Raw resources—images, audio, video, CSS and data—may use their own MIME types; they must be declared in the SOM context and authorized. The browser may reject a destination or offer explicit external navigation; it does not import the destination's content into the current context. CDNs, subdomains, federated authentication and delegation remain open, with no implicit access.

## 5. Destination search

An index discovers site manifests and checks conformance. It may index names, descriptions, categories, announced capabilities and verification time. Search returns destinations, not resources to merge. The user selects a destination or approves suggested navigation. The browser rechecks the site on arrival. Crawlers respect applicable access policies; private content is not indexed by default. A local index of two test sites is sufficient for an MVP.

## 6. Familiar navigation

Address bar (URL or search query), isolated tabs, bookmarks, back/forward, refresh, downloads and cache. History distinguishes navigation, internal routes and compositions. Going back must restore the correct context without reusing another origin's permissions. Downloads are explicit and controlled, and do not constitute execution.

## 7. Tests

NET-01: discover two test origins and select one; NET-02: reject HTML and unknown versions; NET-03: block a resource or redirect to the other origin; NET-04: explicitly navigate to the second origin without mixing data; NET-05: separate caches, handle network errors and navigation cancellation; NET-06: accept an authorized non-SOM media resource.

## 8. Open decisions

Manifest format, potential IANA registration, search and indexing rules, cache/revalidation, HTTP methods and status codes, internal-route URLs, delegated authorization and session policies. Design references: RFC 9110 (HTTP), RFC 8615 (well-known URIs) and RFC 6454 (origins).

## 9. MCP access within the site context

The browser contacts only servers authorized for the current site; it does not automatically reuse a global personal-connector catalog. Discovering tools or resources does not authorize them. MCP version, bootstrap, permissions and schemas are checked under a profile still to be defined. MCP identities do not replace SiteContext; multiple servers and delegation remain open.

Returned links, streams, notifications and cached catalogs remain subject to context controls. Direct loading of authorized CSS/media is a separate transport question; MCP does not require an entire video to be embedded in a tool result. NET-07 (candidate): an MCP tool from site A is unavailable to B. NET-08 (candidate): reject an incompatible MCP version without fallback to a direct business API.

## Alternatives and tradeoffs

Separate HTTP bootstrap and an MCP-hosted SOM are two candidates. A single origin reduces exceptions; controlled delegation supports CDNs and authentication but expands the security surface.
