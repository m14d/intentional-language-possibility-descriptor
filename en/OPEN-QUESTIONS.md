# ILPD — Open questions

[Français](../fr/OPEN-QUESTIONS.md)

The questions below are open for discussion. Candidate approaches and closure criteria are not decisions. See [DECISIONS.md](DECISIONS.md) for accepted principles and [ROADMAP.md](ROADMAP.md) for the work sequence.

## Q-01 — Status, requirements and conformance

**RFC :** 0001 ; all.

Distinguish accepted principles, candidate requirements, options and maturity. Which actors are assessed: document, site, server, browser, runtime, agent, search engine? Strong wording does not automatically imply adoption.

**Closure criterion :** Each initial-profile requirement has a status, actor, observable result and test case. Separate deterministic conformance from intent quality.

## Q-02 — Site definition and technical boundary

**RFC :** 0001, 0002, 0004, 0010, 0012.

Exact origin or semantic authority with delegation? Define subdomains, CDNs, maps, redirects, path/method/argument scope, revocation and non-transitivity. An authorized resource is not necessarily a navigation destination. Sharing an origin does not make every recipient safe.

**Closure criterion :** Allow/deny/new-navigation matrix and execution-time checks with two hostile sites. Single-origin remains a proposal.

## Q-03 — Search and SOM compatibility

**RFC :** 0001, 0004.

Who builds the index, with which versions, evidence and validity periods? Handle misleading manifests, stale results, authentication, unavailability and HTML. Define indexable information without aggregating business data.

**Closure criterion :** Search contract, validation scope and recheck on arrival. Reject a site that became incompatible without claiming permanent conformance.

## Q-04 — ILPD grammar and technical evolution

**RFC :** 0001, 0003.

Define tokens, separators, comments, escapes, encoding, parameterized types, fields/properties, action declarations and extensions. The working EBNF does not fully cover properties such as returns: Collection<Property>. Is a separate canonical format needed?

**Closure criterion :** Unambiguous grammar, diagnostics and consistent positive/negative examples. Distinguish language, protocol and document versions.

## Q-05 — SOM schema, types and revisions

**RFC :** 0002, 0003, 0006, 0008.

Define Action, Permission and Capability and their relations to Possibility/Resource; distinguish Text primitive from data type and define GeoRegion. Specify null/missing/optional, decimals, units, currencies, time zones, equality and identifiers. Reconcile snapshots, data, rights, pagination and streaming.

**Closure criterion :** Serialization-independent abstract model, invariants and compatibility. A currency change must not silently preserve an old value.

## Q-06 — Actions, authorization and sensitive effects

**RFC :** 0001, 0002, 0008, 0010, 0012.

Who classifies effects if a server lies? Separate site claims, browser permission and server business authorization. Bind confirmation to origin/server/tool/arguments/revision. Address files, expiration, sessions, revocation and ambiguous network outcomes.

**Closure criterion :** Action contract, confirmation policy and rejection cases; no automatic duplicate effects after interruption. State limits on remote-server guarantees.

## Q-07 — Expressions and derived data

**RFC :** 0002, 0003, 0006, 0008.

Which bounded language supports filters, aggregation, conversions and cross-field constraints? Define precision, missing values, division by zero, sorting, cycles and budgets. Separate AI synthesis from calculation. Does a filter cover loaded pages or the whole collection?

**Closure criterion :** Same inputs/rules yield the same typed results and provenance. Report zero area and partial collections.

## Q-08 — ICE/ICL and composition

**RFC :** 0001, 0006, 0009.

Adopt these names and a separate language, or start with a command schema? Define COMPOSE/GROUP, TRANSFORM/DERIVE, implicit root, added relationships, writable fields, full plans/diffs, atomicity and asynchronous loading.

**Closure criterion :** Plans with expected results, stale-revision handling and partial failures. No implicit business call or confusion between removing a view and deleting a resource.

## Q-09 — State, events and concurrency

**RFC :** 0005, 0006, 0008.

Define payload, ordering, reentrancy, propagation, cycles and cancellation. Resolve user input concurrent with an earlier plan. Which state survives REMOVE/CREATE, type change, navigation, refresh and closure?

**Closure criterion :** Preserve/migrate/invalidate matrix, user feedback on loss, persistence limits and secret exclusion. A previous valid view does not preserve revoked rights.

## Q-10 — CSS profile, origins and cascade

**RFC :** 0001, 0007, 0011.

Define properties, selectors, inheritance, pseudo-classes, parts and errors. The proposed normal user-over-site priority differs from CSS; an AI origin is not standard. Compare existing origins/layers with extensions; specify !important, animation and transitions.

**Closure criterion :** Deterministic algorithm and site/agent/user conflict table. chart::axis, map::marker and video::controls remain experimental. Make deviations explicit.

## Q-11 — Contracts for twenty elements

**RFC :** 0005, 0006, 0007, 0008.

Define values, states, events, capabilities, constraints, allowed children, errors and CSS for six presentations, twelve interactions and two containers. Specify nesting, forms, Radio, FilePicker, charts, projections, codecs and streams.

**Closure criterion :** Per-element contracts and independent, repeated, linked and invalid examples. Tables/lists and advanced controls require a decision before becoming primitives.

## Q-12 — Accessibility and restructuring

**RFC :** 0001, 0005, 0006, 0007, 0009, 0011.

Choose a verifiable profile: logical/visual order, keyboard, focus, announcements, labels, errors, contrast, motion, zoom, languages and map/chart/media alternatives. Consider nonvisual use.

**Closure criterion :** Keyboard and assistive-technology flows, stable state during recomposition and fallback when an alternative is missing. “Accessible” alone is not a verdict.

## Q-13 — Discovery, HTTP and navigation

**RFC :** 0001, 0004, 0008, 0010.

Define manifest, root, compatibility/versions, methods, status codes, MIME, errors, redirects, cache and local HTTP. Candidate navigation must neither activate resources too early nor reuse the wrong context's permissions.

**Closure criterion :** State machines with permissions, errors and restoration, message fixtures, site/route/composition history, downloads and cancellation. Normative independence from Chromium.

## Q-14 — Agent, privacy and knowledge

**RFC :** 0009, 0010, 0012.

What data reaches a local/remote model, under which consent, retention, logging and budgets? Distinguish general interpretive knowledge from facts used in a view; no external search does not guarantee fidelity.

**Closure criterion :** Provider contract, classification, provenance, injection/leakage cases, novel-intent corpus and thresholds. Controls outside the model; no prescribed provider.

## Q-15 — HTML, JavaScript and Chromium

**RFC :** 0001, 0004, 0010, 0011.

Distinguish a public format requiring no HTML/JS, forbidden executable content, possible separate HTML navigation and internal DOM. Compare native Blink/technical tree, C++ boundaries, adapters, IPC and processes.

**Closure criterion :** Compare CSS/layout/accessibility/security/maintenance; choose platform, revision, CLion/build and update policy. No coded experiments before the stage is opened.

## Q-16 — Complete isolation and security

**RFC :** 0004, 0007, 0008, 0009, 0010, 0011, 0012.

Examine indirect networking, malicious declared resources, special URLs, local services, sessions, storage, caches, model memory and tabs. Define quotas and revocation. Protecting privileged UI does not prove that content cannot draw an imitation.

**Closure criterion :** Threats, boundaries, mediators, rejection cases, measurable limits and realistic guarantees. Explicitly identify what users can authenticate; prompts are insufficient.

## Q-17 — Fallback and user control

**RFC :** 0001, 0008, 0009.

What happens on first visit with neither agent nor previous view? Is deterministic minimal rendering mandatory? How can users freeze a view, correct intent and undo composition without falsely undoing a server action?

**Closure criterion :** First-visit and failure scenarios, preserved valid interactions, visible state and retained work without retaining invalid permissions.

## Q-18 — Provenance, freshness and observability

**RFC :** 0002, 0006, 0008, 0009, 0010, 0012.

Define origin, observation/publication/loading times, freshness, computation lineage, generated synthesis and uncertainty. Diagnose incorrect views without exposing secrets or mixing sites in traces.

**Closure criterion :** Inspectable provenance, completeness limits, revisions and filtered traces. Separate declared from verified information; a page average is not a whole-collection average.

## Q-19 — Conformance and interoperability

**RFC :** All.

Turn scenarios into inputs, preconditions, results, errors, actors and profiles. Define rendering tolerances and agent variability; different views can be equally conforming.

**Closure criterion :** Portable grammar/SOM/actions/navigation/state/CSS/MCP/security corpus with requirement-to-scenario coverage. Evaluate AI quality separately.

## Q-20 — Governance, licensing and publication

**RFC :** README, CONTRIBUTING.

The contribution baseline, CC BY 4.0/MIT licenses and initial maintainer role are defined in CONTRIBUTING.md, GOVERNANCE.md and LICENSE.md. Future collective governance, evolution tracking after the first Git submission and possible standardization remain open. Distinguish opening a repository from official standardization.

**Closure criterion :** An evolution and collective governance process is discussed and accepted; any W3C/IETF submission or separate external communication requires an explicit decision.

## Q-21 — MCP version, transport and extensions

**RFC :** 0004, 0011, 0012.

Which minimum version and compatibility policy? Streamable HTTP over HTTPS is a candidate. Define optional capabilities, extensions, metadata and lifecycle without mixing incompatible mechanisms.

**Closure criterion :** Explicit profile and support/rejection matrix. No implicit fallback to a direct business API.

## Q-22 — MCP bootstrap and server authority

**RFC :** 0001, 0002, 0004, 0010, 0012.

How can SOM and server be discovered without circular dependency? Compare HTTP manifest and MCP-served SOM; specify server count, delegation and identities. Separate business server, AI provider and authorization server.

**Closure criterion :** Initial/external flows with domains, redirects and credentials checked before calling. Do not automatically import global personal connectors.

## Q-23 — SOM–MCP mapping and data

**RFC :** 0002, 0003, 0005, 0008, 0012.

Define tool/resource bindings, business types/JSON Schema, missing/conflicting schemas, structured results, pagination, freshness and provenance. How are CSS, media and large files transported? A received URI is not permission.

**Closure criterion :** Preserved data/constraints, explicit errors and no invented facts to satisfy expected types.

## Q-24 — MCP execution and security

**RFC :** 0006, 0008, 0009, 0010, 0012.

Define stale catalogs, revocation, cancellation, late responses, additional requests, repeated calls, errors and idempotency. Annotations are not authorization; different servers may expose identical tool names.

**Closure criterion :** MCP-01 through MCP-12, authority matrix and controls against leaks, unauthorized local access and server confusion, independent of prompts.

## References and discussion

The CSS question refers to [CSS Cascade ordering and origins](https://www.w3.org/TR/css-cascade-5/#cascade-sort). MCP sources are collected in [RFC-0012](RFC-0012-MCP.md). Other items are project design questions, not demonstrated defects in existing software.

Start with Q-02 and Q-22. Answers must be reflected in the affected RFCs and their translations, including rationale, alternatives and conformance criteria.
