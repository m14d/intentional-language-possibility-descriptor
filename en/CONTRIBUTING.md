# Contributing to ILPD

[Français](../fr/CONTRIBUTING.md)

## Purpose

The project is designed for open discussion and collective contribution. An RFC is a reasoned proposal subject to criticism; discussion is not a decision. Issues are used for questions and proposals; pull requests are used to review and integrate changes. See [governance](GOVERNANCE.md), the [code of conduct](CODE_OF_CONDUCT.md) and the [security policy](SECURITY.md).

## Proposing a contribution

1. Describe the concrete need, affected users and RFCs.
2. Review the documented principles, proposals and open questions.
3. Present the proposed choice, alternatives and tradeoffs.
4. Explain security, privacy, accessibility, compatibility and implementation implications.
5. Provide examples and observable positive and negative conformance criteria.
6. Update both languages and affected dependencies.
7. Submit the text for review; address objections before requesting adoption.

Contributions may address specifications, examples, terminology, translations, threat models or conformance scenarios. The development phase will be opened separately.

## RFC structure

Each RFC contains: identifier and title; status; abstract or purpose; motivation; terminology and scope; technical proposal; requirements; examples; applicable security/privacy and accessibility considerations; alternatives; conformance; open questions; references. Sections may be combined when that improves readability.

Use MUST, MUST NOT, SHOULD, SHOULD NOT and MAY according to RFC 2119/8174. A MUST in a proposal remains a candidate requirement until adoption. Clearly identify non-normative examples and unresolved limitations.

## Review and decisions

Michel Dourneau (`@m14d`), the initial maintainer, resolves major decisions under the [governance policy](GOVERNANCE.md). Objections are assessed on technical merit rather than message count. A proposal must explain its impact on dependent RFCs; no contribution silently changes project principles.

The ICE/ICL names, syntaxes and experimental profiles are open for discussion. Every proposal must consider preservation of site context, constraints and permissions.

## Languages and attribution

Maintain matching files and identifiers in `fr/` and `en/`. Translate requirements, examples, caveats and questions, not just summaries. If versions differ, raise the issue and review both.

Diagrams in the [visual guide](VISUAL-GUIDE.md) are Mermaid sources editable in Markdown. Preserve the same nodes, branches and exchanges in both languages, translate labels and provide a textual explanation. State the status of the illustrated mechanisms and the relevant RFCs. Check Mermaid syntax and rendering when editing a diagram: the Python documentation check does not verify that rendering.

The initial project author may be identified separately from an RFC's authors and contributors. Credit only identified contributions, and do not equate attribution with approval or exclusive ownership.

## Preparing the repository

The corpus presents its current design directly: no editorial dates, changelog or account of corrections before the first Git submission. Evolution tracking will be defined afterward. This does not prevent specification of technical versioning for ILPD documents or the protocol.

Examples use reserved domains and fictional data. Do not claim endorsement by IETF/W3C, Chromium or MCP. Standardization submissions and releases remain subject to an explicit project-lead decision.

## First GitHub contribution

1. Read the affected RFCs and search existing issues. For a major choice, first open an issue using the “RFC proposal / Proposition de RFC” template; a small correction may go straight to a pull request.
2. Click **Fork** to create a copy under your account. No write access to the main repository is needed.
3. Clone your fork, create a focused branch and edit the corresponding FR/EN files. Replace `YOUR_USERNAME` below with your GitHub username.
4. Review the diff, stage only the intended files and run `python3 tools/check_docs.py`. Never force-add an ignored file.
5. Create a commit describing the result, push your branch and open a pull request against `m14d/intentional-language-possibility-descriptor`, targeting `main`. Complete the template and link the issue.
6. Respond to comments and add corrections on the same branch. The maintainer merges after review; automated checks do not constitute RFC adoption.

```sh
git clone https://github.com/YOUR_USERNAME/intentional-language-possibility-descriptor.git
cd intentional-language-possibility-descriptor
git remote add upstream https://github.com/m14d/intentional-language-possibility-descriptor.git
git switch -c docs/clarify-site-boundary
```

After editing, replace the example paths with the actual affected files:

```sh
git diff
git add fr/RFC-0004-PROTOCOL.md en/RFC-0004-PROTOCOL.md
python3 tools/check_docs.py
git diff --cached
git commit -m "Clarify site boundary terminology"
git push -u origin docs/clarify-site-boundary
```

The repository requires Python 3.9 or later only for documentation checks, with no external Python dependency. The check validates FR/EN files, heading levels, identifiers, normative terms, JSON examples, local file links and exclusions of tracked files. It does not validate translation meaning, link anchors, external links, ILPD syntax or browser conformance. Without a Git repository, tracked-file validation is reported as not performed.

## Translation and attribution

Issues and discussions may be written in French or English. If you cannot translate a change, open a draft pull request and ask for help; merging waits for both language versions to be consistent. Technical terms, identifiers and structured examples must remain consistent.

Contributions are attributed through Git and pull requests. An RFC may identify its authors and editors where known, separately from the initial project author. Using AI does not remove the need to review content, verify sources and hold the necessary rights; disclose its use when that helps reviewers assess a substantial contribution.

## Contribution rights

By submitting content intended for inclusion, you confirm that you have the necessary rights and offer it under the applicable license: **CC BY 4.0** for prose, **MIT** for code/data/grammar examples, configuration and tooling. See [LICENSE.md](../LICENSE.md) for precise scopes. You retain your rights; no copyright assignment or separate contributor agreement is required.

Do not include work owned by an employer or third party without compatible authorization. Preserve applicable attribution and licenses. Never commit credentials, personal data or local configuration files. `AGENTS.md` is a local file excluded from the repository.
