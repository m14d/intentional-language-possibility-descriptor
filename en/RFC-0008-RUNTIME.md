# RFC 0008 — Runtime, state, forms and actions

| Metadata | Value |
|---|---|
| Identifier | RFC-0008 |
| Project | ILPD — Intentional Language Possibility Descriptor |
| Status | Draft — request for comments |
| Language | English |

[Français](../fr/RFC-0008-RUNTIME.md) · [RFC index](README.md)

**Dependencies and cross-references :** [RFC-0002](RFC-0002-SOM.md), [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0010](RFC-0010-SECURITY.md).

**Document status:** an open specification proposal, not an official IETF RFC or W3C standard. MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are interpreted according to [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), only when capitalized. Their strength does not change a proposal's candidate status.

**Participation:** see [CONTRIBUTING.md](CONTRIBUTING.md). Examples are illustrative until the relevant grammar or profile is stabilized.

## Motivation

Interactions must remain reliable without a model call for every event; business validation cannot depend on AI.

## 1. Purpose

The runtime handles deterministic interactions without an AI call for every event. It maintains SiteContext state, validates input, executes declared actions and applies results. The server remains responsible for business validation and authorization.

## 2. Typed state and bindings

Separate read-only source data, derived data, interface state, form drafts and action results. Secrets use a dedicated compartment. Fields have stable identifiers and types independent of widgets. Multiple compatible controls may read/write shared state through authorized bindings. Event propagation is bounded, with cycle detection and reproducible ordering.

Candidate events: `change`, `select`, `focus`, `blur`, `submit`, `play`, `pause`, `seek`, `zoom`, `error`. They carry a source, typed value and context revision. Stale or out-of-context events are rejected.

## 3. Forms

From a possibility's parameters, the agent constructs a Form or standalone controls. The runtime validates required values, types, bounds, units, enums and cross-field constraints. Errors are associated with fields and accessible. Invalid forms do not submit; valid fields retain their values. Recomposition preserves compatible drafts by parameter identifier rather than control position.

FilePicker requires user selection. Password uses a secure control; secrets are neither injected into AI context nor written to history or CSS. Unknown fields and incompatible constraints are not silently converted.

## 4. Business-action execution

A declared action has an identifier, parameters, result, binding to an authorized MCP server/tool and an effect classification. MCP transport remains controlled by the browser. Site metadata is checked; an unclassified action is treated cautiously. The runtime checks revision, context, permission and validation before network access.

```text
Idle → Editing → Validating → AwaitingConfirmation (si nécessaire)
     → Submitting → Succeeded | Failed | Cancelled
```

Sensitive-action confirmation must show meaningful parameters in trusted browser UI. Non-idempotent operations are not automatically retried after ambiguous network outcomes; server idempotency strategy remains to be defined. No success is displayed before a valid response. Network cancellation does not guarantee server transaction cancellation.

## 5. Response and recomposition

Results are validated against their SOM type and associated with the originating action and context. Late responses from a closed context are ignored. The agent may propose a view using an authorized result. The runtime preserves compatible input, selection, playback and zoom. Schema changes explicitly invalidate incompatible values.

## 6. Tests

RUN-01: Money entry through two bound controls; RUN-02: reject an out-of-range value without a server request; RUN-03: recompose without losing a draft; RUN-04: native confirmation for sensitive actions; RUN-05: ignore a late response from another context; RUN-06: network failure without false success or duplicate mutation; RUN-07: no secrets in prompts, logs or exportable state; RUN-08: map/chart interaction without AI.

## 7. Open decisions

Exact event contracts, concurrency, cross-field expressions, authentication and session handling, idempotency, streaming, draft persistence, local actions, confirmation policy and propagation budgets.

## 8. Proposed MCP execution

Before a call, reconcile the SOM possibility, available tool, schemas, context and current permissions; tool annotations are not authorization. Afterward distinguish network failure, protocol error, business error and valid typed result. An MCP error must not be injected as ordinary business data.

Server, tool and argument identities remain linked to the applicable confirmation. Catalog changes, continuations, subscriptions, errors and ambiguous mutations belong in the profile still to be defined. The runtime may execute an already-bound call without consulting AI again. MCP does not itself supply business idempotency. See [RFC-0012](RFC-0012-MCP.md), MCP-01 through MCP-12.

## Alternatives and tradeoffs

Widget-attached state is simple but fragile during recomposition. Independent business state supports preservation at the cost of explicit binding and conflict rules.
