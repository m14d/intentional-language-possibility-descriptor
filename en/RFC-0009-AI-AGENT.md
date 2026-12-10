# RFC 0009 — AI agent and intent understanding

| Metadata | Value |
|---|---|
| Identifier | RFC-0009 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0009-AI-AGENT.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0002](RFC-0002-SOM.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0010](RFC-0010-SECURITY.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

The agent must create new representations while remaining bounded by site capabilities, privacy and browser validation.

## 1. Purpose

The browser agent interprets intent and builds composition/adaptation plans from the current site's SOM. It has neither arbitrary Internet access nor greater rights than the browser. The user controls navigation and sensitive actions.

## 2. Inputs and outputs

Authorized inputs: user intent, validated SOM or relevant subgraph, engine types/capabilities, current composition, interface preferences, non-sensitive state and explicitly authorized data. Outputs: a proposed structured ICL plan (RFC-0006), candidate CSS (RFC-0007), clarification request or explanation of impossibility. A model never directly sends network requests or modifies privileged state.

## 3. Proposed pipeline

`IntentResolver → CapabilityResolver → ConstructionPlanner → PlanValidator → ICE → Runtime/Renderer`.

The agent distinguishes presentation, analysis, navigation and business-action requests. A new intent must be able to produce an unplanned view. Missing resources or impossible computations are reported without substitution from external sources.

Example: a resource includes dates, prices, areas and coordinates. The agent may choose a trend chart, map and text. The runtime computes ratios with units and handles missing values; the model may explain results but does not fabricate observations.

## 4. Provider contract

A model-independent interface receives filtered context and returns structured output. Local and remote providers are possible; none is prescribed. A remote provider receives only necessary information under an explicit user policy. Secrets, passwords and private files are not sent by default. Authorized technical transfer to an AI provider does not grant cross-site search permission.

## 5. Security and reliability

Text, images, transcripts, descriptions and SOM resources are untrusted and may contain prompt injection. They confer no permissions. Security policies are enforced outside the model. Plans are validated and bounded in size/cost; structured errors and bounded repair attempts are used. Generated summaries are identified with available sources.

## 6. Experience and fallback

Display generation state without blocking existing interactions; allow cancellation and retain the last valid view. If the agent is unavailable, support a minimal deterministic composition from standardized resources and controls. Already-bound actions may continue when valid. Recomposition preserves useful state. Ambiguous requests that could change data require appropriate clarification or confirmation.

## 7. Evaluation

AI-01: produce two new compositions for two intents on the same SOM; AI-02: handle an intent not covered by a template; AI-03: refuse unavailable information without external aggregation; AI-04: ignore injection in site text; AI-05: invalid plan leaves the view intact; AI-06: model failure with fallback; AI-07: no secrets in provider context. Measure plan conformance, intent satisfaction, data fidelity, latency, cost and failure rate. Thresholds require a reproducible corpus.

## 8. Open decisions

Providers and local/remote operation, exact request schema, planning/repair strategies, maximum context, privacy policy, metrics and evaluation corpus. A simulated agent tests the engine but does not establish prototype intelligence.

## 9. Business capabilities through MCP

The agent uses SOM possibilities bound to the site's authorized MCP servers, not an unrestricted external-connector collection. It prepares arguments and action requests; the runtime validates and transmits operations. MCP prompts, descriptions and results are unprivileged content. MCP provenance does not protect against injection.

A model provider and a business MCP server have distinct roles. Choosing MCP selects no AI provider and grants no additional data-sharing permission. Tools replace neither SOM rules nor intentional composition. See [RFC-0012](RFC-0012-MCP.md).

## Alternatives and tradeoffs

A local model limits transfers but depends on device resources; a remote model requires a data contract. The provider must not define business capabilities or permissions.
