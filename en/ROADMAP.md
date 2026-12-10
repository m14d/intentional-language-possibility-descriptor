# ILPD — Roadmap

[Français](../fr/ROADMAP.md)

## Objective

Produce specifications precise enough for independent implementations. The vision is defined; detailed contracts remain to be formalized. This plan sets no deadlines and does not authorize implementation.

## Design

| Stage | Deliverable | RFCs / questions | Exit criterion |
|---|---|---|---|
| C1 — Scope | Glossary, statuses, actors, site boundary and MCP server authority | 0001, 0004, 0010, 0012; Q-01/02/03/13/16/22 | Access matrix and discovery flows without site merging |
| C2 — SOM and language | Abstract model, types, constraints, actions, permissions, MCP mapping and grammar | 0002, 0003, 0012; Q-04/05/06/07/18/23 | Complete examples, unambiguous rules and expected diagnostics |
| C3 — Composition/runtime | Plans, events, state, concurrency, MCP calls and action lifecycle | 0005, 0006, 0008; Q-06/08/09/24 | Before/after states, errors, preservation and observable controls |
| C4 — Elements/CSS | Twenty element contracts, CSS profile, cascade and accessibility | 0005, 0007, 0011; Q-10/11/12 | Value/event/style matrices and accessible user flows |
| C5 — Agent | Provider, minimization, provenance, intent, MCP prompts/results and fallback | 0009, 0010; Q-14/17/18/24 | Normal, failure and hostile-content cases with explicit limitations |
| C6 — Conformance | Profiles, fixtures, errors, versions and requirement/scenario coverage | All; Q-01/19/21 | Reproducible positive/negative outcomes and permitted variations |
| C7 — Chromium feasibility | Compare Blink options, C++ core, MCP adapter, CLion, build, IPC and isolation | 0007, 0010, 0011; Q-15/16/21 | Documented alternatives/risks and future experimental protocol |
| C8 — Review | Cross-RFC consistency and prototype scope | All | Discuss choices, then explicitly open development |

Documentary Chromium research may inform earlier stages; it does not authorize a coded prototype. Security, privacy and accessibility accompany every stage. Both languages are maintained together.

## Reference flows

| Situation | Outcome to specify |
|---|---|
| Search then visit immo.example | Recheck compatibility, activate after validation, do not import search content |
| Map then price-per-area comparison | Same SOM, typed calculations with provenance, no fabricated data |
| Input during recomposition | Preserve compatible values and handle conflicts explicitly |
| MCP call with significant effects | Validation, rights, applicable trusted confirmation and checked result |
| Unauthorized tool or changed catalog | Revalidate and reject deterministically |
| External URI in CSS, media or MCP result | Control loading; no implicit expansion of scope |
| First visit with unavailable agent | Defined fallback without assuming a previous valid view |
| Navigation during mutation | No context mixing; ambiguous outcome without automatic duplication |

## Risks to investigate

Overly permissive or impractical site boundaries; permissions inferred from hostile server claims; incompatible CSS cascade; partial data presented as complete; lost input or stale confirmations; data leakage to an AI provider or MCP server; Chromium-dependent standards; unreproducible conformance.

## After design

The P0–P7 experimental plan in RFC-0001 and RFC-0011 then covers the standalone model, composition, rendering, interactions, real agent, navigation and Chromium. Demonstration sites use MCP. Phases depend on design decisions and explicit opening of development.

Licenses and initial participation rules are defined in CONTRIBUTING.md, GOVERNANCE.md and the community policies. Apply and verify GitHub settings before opening contributions; future collective governance and possible W3C/IETF engagement remain open for discussion. Evolution tracking will be defined after the first Git submission.

## Next discussion

Define a site and its authorized resources (Q-02), and discovery/authority of its MCP servers (Q-22). This affects networking, maps/media, styles, permissions and sessions.
