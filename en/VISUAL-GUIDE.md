# ILPD — Visual guide

[Français](../fr/VISUAL-GUIDE.md) · [RFC index](README.md)

## Reading the diagrams

This guide explains project responsibilities and flows. It is **informative**: it creates no requirements, replaces no RFC and describes no existing implementation. The diagrams distinguish accepted principles from proposed mechanisms. Their boundaries represent logical responsibilities, not mandated processes, libraries or threads.

Each diagram includes a textual explanation so it can be understood without graphical rendering. Mermaid sources remain in this document; both languages preserve the same node identifiers, branches and exchanges. No performance figures are assumed.

| Diagram | Illustrated question | References |
|---|---|---|
| D1 — Responsibilities | Who describes, decides, controls and displays? | RFC 0001, 0009, 0010, 0012 |
| D2 — Navigation | When can a site become active? | RFC 0004, 0012 |
| D3 — Recomposition | How can a new view be proposed without losing useful state? | RFC 0006, 0008 |
| D4 — Local interaction | How can a map drive a chart without an AI call? | RFC 0006, 0008 |
| D5 — MCP action | Where are arguments, permissions and results checked? | RFC 0008, 0010, 0012 |
| D6 — Isolation | What happens to a response from the previous site? | RFC 0004, 0010, 0012 |
| D7 — Contribution | How can a project change be proposed? | CONTRIBUTING, GOVERNANCE |

## D1 — Allocation of responsibilities

**Accepted principles:** the site describes its possibilities; the agent proposes a representation; the browser controls execution; CSS styles elements. Remote business capabilities use MCP. **Illustrated proposal:** the separation of blocks below, plan format and precise MCP client integration remain open for discussion.

```mermaid
flowchart TD
    U["User"] -->|"Intent"| A["AI agent"]
    subgraph SITE["Visited site"]
        D["ILPD / SOM description"]
        M["Business MCP server"]
        C["Declared CSS and media"]
    end
    subgraph BROWSER["Browser responsibilities"]
        V["Validation and site boundary"]
        S["Validated SOM"]
        P["Plan and CSS validation"]
        R["Deterministic runtime"]
        N["Network controls and MCP client"]
        E["Style and rendering"]
    end
    D --> V
    V --> S
    S -->|"Authorized context"| A
    S -->|"Types and constraints"| R
    A -->|"Proposed composition"| P
    A -->|"Proposed action"| R
    P -->|"Validated composition"| R
    R -->|"State and elements"| E
    R -->|"Validated operation"| N
    N -->|"Authorized call"| M
    M -->|"Result to validate"| N
    N -->|"Result associated with its context"| R
    C -->|"Controlled loading"| V
    V -->|"Authorized resources"| E
    E -->|"Interface"| U
    U -->|"Previously bound interaction"| R
```

**Reading:** an intent may produce a new composition or an action request. Previously bound interactions reach the runtime directly. A server result still passes validation before becoming data used by the interface. The agent has no direct connection to the business server.

The Agent block denotes a logical role: the provider may be local or remote, under a privacy contract still to be defined. A remote AI provider is not the business MCP server. Secrets are not part of the context intended for the model. Transport for descriptions, CSS and media remains open; the arrows prescribe no endpoints.

**Further reading:** [RFC-0001](RFC-0001-ILPD.md), [RFC-0009](RFC-0009-AI-AGENT.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0012](RFC-0012-MCP.md); Q-02, Q-14, Q-16 and Q-21 through Q-24 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D2 — Navigating to a site

**Accepted principles:** search offers SOM-compatible destinations; the user visits a site; compatibility is checked again. **Proposed flow:** a candidate context is prepared before replacing the active context. Bootstrap, its transports and the detailed order of checks remain open.

```mermaid
flowchart TD
    U["Navigation request"] --> Q{"URL or search?"}
    Q -->|"URL"| D["Chosen destination"]
    Q -->|"Search"| I["SOM-compatible destinations"]
    I -->|"User choice"| D
    D --> P["Prepare a candidate context"]
    P --> B["Controlled discovery and loading"]
    B --> V{"Valid description, versions and boundary?"}
    B -->|"Network failure"| X["Explain rejection"]
    V -->|"No"| X
    V -->|"Yes"| A["Activate the new context"]
    X --> K["Keep the previous context if one exists"]
    A --> F["Build the site view"]
```

**Reading:** search leads to choosing a destination. Its results do not become business data for the view. Discovery may load necessary descriptions under browser control; no plan or active resource from the candidate context executes before validation. An incompatible site does not become active.

The first load does not assume a previous view to restore. Fallback without an agent, validation limits and the index's compatibility evidence remain to be specified. The diagram chooses neither `/.well-known/ilpd` nor an MCP resource as the definitive bootstrap.

**Further reading:** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0012](RFC-0012-MCP.md); Q-02, Q-03, Q-17 and Q-22 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D3 — Building and recomposing a view

**Accepted principles:** the agent may create a new view; the browser validates its proposals and preserves useful compatible state. **Proposed mechanism:** structured plan, candidate tree, revisions and atomic application. ICE and ICL remain working names.

```mermaid
flowchart TD
    U["Intent and authorized state"] --> A["Agent: propose a plan"]
    A --> V{"Valid context, sources, types, limits and CSS?"}
    V -->|"No"| X["Reject with diagnostics"]
    V -->|"Yes"| T["Prepare a candidate composition"]
    T --> C{"Valid structure, bindings and accessibility?"}
    C -->|"No"| X
    C -->|"Yes"| S["Prepare compatible state preservation"]
    S --> R{"Plan still applicable to current state?"}
    R -->|"No"| X
    R -->|"Yes"| N["Apply prepared composition and state"]
    X --> O["Keep the last valid view"]
    N --> E["Render the new view"]
```

**Reading:** an error in the proposal does not cause only its valid portion to be applied. Input, selection, zoom or playback may be preserved if their identities, types and constraints remain compatible. Incompatible values receive explicit handling; they are not silently converted.

Concurrency rules and the precise timing of state transfer remain open. Removing an element from a view does not delete its business resource. Recomposition and a remote mutation do not form a distributed transaction; undoing a view does not undo a server effect.

**Further reading:** [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0008](RFC-0008-RUNTIME.md); Q-08 and Q-09 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D4 — Local interaction without new AI planning

**Accepted principle:** the runtime executes previously bound deterministic interactions. **Proposed example:** a map selection filters a chart using data that is already loaded and authorized. The exact event and filtering expression contracts remain to be defined.

```mermaid
sequenceDiagram
    participant U as User
    participant M as Map
    participant R as Runtime
    participant C as Chart
    U->>M: Select an area
    M->>R: Typed selection event
    R->>R: Check context, value and binding
    alt Invalid or stale event
        R-->>M: Explain rejection, preserve valid state
    else Valid event
        R->>R: Filter loaded data within permitted limits
        R->>C: Update the bound dataset
        C-->>U: Display the filtered chart
    end
```

**Reading:** no AI or server call is needed in this scenario. The agent may have built the binding earlier, but each selection change does not trigger new planning.

If the loaded data is partial, the result remains partial and the interface indicates this. Obtaining more data requires an authorized business read following the MCP flow in D5; local filtering grants no implicit loading permission.

**Further reading:** [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0008](RFC-0008-RUNTIME.md); Q-07, Q-09 and Q-10 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D5 — Controlled execution of an MCP action

**Accepted principles:** remote business capabilities use MCP; validation and permissions are deterministic; the server checks its own business rules. **Proposed flow:** bind the operation to its context, arguments and applicable confirmation. The MCP profile, errors and idempotency remain to be specified.

```mermaid
sequenceDiagram
    participant U as User
    participant R as Runtime
    participant B as Browser controls
    participant S as Site MCP server
    U->>R: Submit a previously bound action
    R->>R: Check SOM binding, arguments, context and permissions
    alt Invalid request
        R-->>U: Errors, no server call
    else Valid request
        opt Confirmation required by policy
            R->>B: Present the operation and its parameters
            B->>U: Request trusted confirmation
            U-->>B: Accept or refuse
            B-->>R: Decision bound to the operation
        end
        R->>R: Revalidate conditions before sending
        alt Refusal, revocation or operation no longer valid
            R-->>U: No server call
        else Operation still authorized
            R->>B: Request MCP transmission
            B->>B: Check destination and network authorization
            alt Destination rejected
                B-->>R: Transmission denied
                R-->>U: Diagnostic
            else Destination authorized
                B->>S: Transmit the MCP operation
                S->>S: Check permissions and business rules
                alt Response received
                    S-->>B: Result or business error
                    B-->>R: Response associated with the operation
                else No response or interrupted transport
                    B-->>R: Transport error, possible effect unknown
                end
                R->>R: Classify outcome and check context and any result
                R-->>U: Validated result or diagnostic, no false success
            end
        end
    end
```

**Reading:** discovering a tool does not authorize it. Any required confirmation is presented by trusted browser UI. Conditions may change during confirmation; they are checked before transmission. The server may still reject a request accepted by the browser.

The absence of a response proves neither success nor the absence of a server effect. A mutation with an ambiguous outcome is not blindly retried. A malformed result, business error or response from a closed context does not become normal data for the active site. The diagram's final message may therefore report uncertainty. Returned URIs undergo their own checks before loading.

**Further reading:** [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0012](RFC-0012-MCP.md); Q-06, Q-21, Q-23 and Q-24 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D6 — Changing sites during a call

**Accepted principle:** site A's data and permissions are not implicitly transferred to site B. **Proposed scenario:** B is validated and becomes active while a mutation from A still has no response. Cancellation and business reconciliation strategies remain open.

```mermaid
sequenceDiagram
    participant U as User
    participant N as Browser and runtime
    participant A as Site A server
    participant B as Site B
    N->>A: Authorized MCP call in context A
    U->>N: Navigate to B
    N->>B: Controlled discovery and loading
    B-->>N: Candidate description
    N->>N: Validate B before activation
    alt B is rejected
        N-->>U: Explain rejection, A remains the active context
    else B is validated
        N->>N: Activate B and close context A
        N-->>U: Present B with its own boundary
        A-->>N: Late response to A's call
        N->>N: Exclude that response from context B
    end
```

**Reading:** a response may arrive after navigation; it retains its origin and does not modify B. If B cannot be activated, context A remains active under flow D2; a response from A then follows that context's normal validation.

Closing A does not guarantee cancellation of a mutation already received by its server. Any status lookup and reconciliation mechanisms remain associated with the original operation. The diagram defines neither persistence for that operation nor permission to query A from B.

**Further reading:** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0012](RFC-0012-MCP.md); Q-02, Q-06, Q-13 and Q-24 in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D7 — Contributing to an RFC

**Working process:** this flow follows the contribution guides. It does not define an ILPD protocol or certify that GitHub protections are enabled. Major decisions remain subject to discussion with the maintainer.

```mermaid
flowchart TD
    P["Need or correction"] --> M{"Major architectural choice?"}
    M -->|"Yes"| I["Issue: problem, alternatives and impacts"]
    I --> D["Discussion with the maintainer"]
    D --> F["Fork and working branch"]
    M -->|"No"| F
    F --> T["FR / EN text, examples and diagrams"]
    T --> R["Pull request and documentation checks"]
    R --> V{"Satisfactory review and consistency?"}
    V -->|"Corrections needed"| T
    V -->|"Yes"| A["Maintainer decision"]
    A -->|"Accepted"| G["Merge with explicit status"]
    A -->|"Deferred or rejected"| X["Explain the reason in the discussion"]
```

**Reading:** a simple correction may go straight to a pull request. An incomplete translation may be submitted as a draft with a request for help. Technical and language review remain necessary even when automated checks pass. Merging documentation does not automatically adopt an experimental proposal.

When editing a diagram, update its equivalent in the other language, its textual explanation and affected references. Review error and cancellation paths as carefully as the normal flow. If a diagram reveals an inconsistency between RFCs, open a discussion instead of silently choosing a new rule.

**Further reading:** [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md) and [ROADMAP.md](ROADMAP.md).
