# RFC 0010 — Security, isolation and privacy

| Metadata | Value |
|---|---|
| Identifier | RFC-0010 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0010-SECURITY.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0009](RFC-0009-AI-AGENT.md), [RFC-0011](RFC-0011-CHROMIUM.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

Structurally valid site content and model outputs may still be hostile; guarantees must be enforced outside the model.

## 1. Threat model

Untrusted inputs: manifests, ILPD documents, SOM, data, media, CSS, network responses, text and AI output. Main threats: prompt injection, exfiltration, origin confusion, unauthorized actions, visual deception, denial of service and compromised parsers/decoders. TLS protects transport, not content trustworthiness.

## 2. Boundaries

SiteContext carries origin identity and authorization. The proposed initial profile denies out-of-origin resources by default. The browser checks every request and redirect, including CSS, maps, fonts, media and data. The agent cannot merge sites or request direct access to an arbitrary URL. Search indexes are separate from site contexts. Caches, data and permissions are partitioned by context/origin under a policy still to be defined.

## 3. Access control

A deterministic mediator controls resources, actions, files and capabilities. A permission is scoped to an origin, context and operation; neither site nor model can grant itself permission. Every request is checked at execution time, not merely during plan generation. Secrets/tokens are excluded from composition instructions, logs and prompts. Permissions do not implicitly cross navigation boundaries.

## 4. AI and hostile content

Treat site descriptions as data. Instructions in resources cannot change agent rules or permissions. Reject non-conforming plans; never interpret arbitrary code. Isolate AI providers, filter data and explicitly control sharing with remote models. A summary distinguishes source content from generated content.

## 5. Actions and trusted interfaces

Sensitive actions and file requests use browser controls that the site cannot style. Confirmations show origin, action and meaningful parameters. CSS/composition cannot cover or impersonate these controls with privileged authority or trigger hidden server actions. Permissions can be revoked under browser policy.

## 6. Resource limits and resilience

Retain Chromium process isolation where possible; place parsers, decoders, style and rendering within appropriate boundaries. Bound document size, depth, references, computation time, memory, request count and streaming rate. Reject malformed input, use fuzz testing and expose non-sensitive errors. Failure preserves the last valid composition or a native rejection view. Concrete limits need measurement.

## 7. Tests and review

SEC-01: injection via SOM text and CSS; SEC-02: block cross-origin resources and redirects; SEC-03: AI plan requests an undeclared action; SEC-04: no secrets in traces; SEC-05: trusted confirmation for sensitive actions; SEC-06: overload, cycles, depth and malformed documents; SEC-07: closed context and late responses; SEC-08: cache/permission separation; SEC-09: CSS cannot cover native UI; SEC-10: no execution of site-supplied HTML/JS content.

## 8. Open questions

Formal permission model, process isolation, authentication, local storage, special URLs and local services, network identities and AI providers, logging policy and vulnerability reporting. Independent security review is needed before public distribution of an experimental browser.

## 9. MCP boundary

Isolation invariants apply to MCP: no site merging or model-granted permissions. A site cannot cause a local command to start an MCP server. An MCP endpoint and a returned URI pass network controls even if their schema is valid.

The proposed profile must bind server, catalog, tools, credentials, results and subscriptions to SiteContext and authorized identity; handle catalog changes, revocation, additional server requests, redirects and embedded links; and bind confirmations to actual operations. A token intended for one server must not be forwarded to another. Server metadata and effect hints do not prove honesty.

MCP authorization replaces neither ILPD consent nor server validation. OAuth discovery and AI providers may require communications separate from business-data boundaries; these must be specified without a general exception. The browser cannot prove that a remote server performs no internal aggregation. See [RFC-0012](RFC-0012-MCP.md) for sources and adversarial scenarios.

## Alternatives and tradeoffs

Prompt-only policies provide no execution boundary. Deterministic mediation is necessary; exact process and permission partitioning requires evaluation.
