# ILPD — Intentional Language Possibility Descriptor

> HTML describes a page. ILPD describes a space of possibilities.

ILPD is a proposed language for an intentional Web. A site exposes semantic data, business capabilities and constraints. A browser agent builds and adapts an interface to the user's intent, while a deterministic runtime enforces validation, permissions and site isolation.

Business capabilities are exposed through **Model Context Protocol (MCP) servers**. **CSS** remains the styling language. **Chromium** is the experimental browser target, with a **C++** reference implementation designed to be developed using **CLion**. The specification remains independent of Chromium.

## Choose a language

| Documentation | Entry point | Participation |
|---|---|---|
| Français | [Documentation et index des RFC](fr/README.md) | [Contribuer](fr/CONTRIBUTING.md) |
| English | [Documentation and RFC index](en/README.md) | [Contributing](en/CONTRIBUTING.md) |

Both directories contain the complete RFC collection, design principles, roadmap and open questions. Matching filenames identify equivalent documents in both languages.

Explore the architecture and workflows in the visual guide: [English](en/VISUAL-GUIDE.md) / [Français](fr/VISUAL-GUIDE.md). Seven diagrams explain responsibilities, navigation, recomposition, local interactions, MCP actions, site isolation and contributions, with textual explanations and links to the relevant RFCs.

## Status

This repository contains **Requests for Comments**, intended for technical review and collaborative design. It does not contain an operational browser or claim standards-body approval. Accepted project principles and unresolved proposals are identified separately; illustrative syntax is not a finalized grammar.

Start with RFC-0001 for the overall model and RFC-0012 for MCP integration. Contributions should explain the problem, alternatives, security and accessibility implications, and observable conformance criteria. The [contribution guide](en/CONTRIBUTING.md) describes the review process and bilingual expectations.

## Scope

Users navigate to individual sites. The browser enforces each site's authorized resource boundary; the agent does not freely aggregate information across sites. MCP supplies the business integration protocol, while ILPD/SOM supplies semantic meaning and the browser remains responsible for controlled execution.

## Attribution and licensing

Initial project author: **Michel Dourneau**. RFC authorship and contributions should be attributed separately where applicable; project authorship does not imply sole authorship of every future RFC.

Documentation and RFC prose are licensed under **CC BY 4.0**. Code, configuration, tooling and embedded code/data/grammar examples are licensed under **MIT**, as detailed in [LICENSE.md](LICENSE.md) and [LICENSE-CODE](LICENSE-CODE). Contributions use the same applicable licenses; contributors retain their rights.

The project does not claim endorsement by IETF, W3C, Chromium or MCP maintainers.

## Join the project

The project belongs to **[m14d](https://github.com/m14d)**. Start with an issue to discuss a design question, or fork the repository and submit a pull request for a focused correction. French and English contributions are welcome. Both language versions must remain equivalent before merging; translation help can be requested in a draft pull request.

- [Contributing](en/CONTRIBUTING.md) / [Contribuer](fr/CONTRIBUTING.md)
- [Governance and access](en/GOVERNANCE.md) / [Gouvernance et accès](fr/GOVERNANCE.md)
- [Code of conduct](en/CODE_OF_CONDUCT.md) / [Code de conduite](fr/CODE_OF_CONDUCT.md)
- [Security policy](en/SECURITY.md) / [Politique de sécurité](fr/SECURITY.md)

Repository maintenance tools validate document structure and links; they do not implement ILPD or certify conformance. Run `python3 tools/check_docs.py` locally. CI additionally checks tracked-file exclusions with `--require-git`.
