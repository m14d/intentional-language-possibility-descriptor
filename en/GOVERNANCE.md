# Governance and repository access

[Français](../fr/GOVERNANCE.md)

## Responsibility

The project repository is `m14d/intentional-language-possibility-descriptor`, under Michel Dourneau's personal account (`@m14d`). Michel is the initial author and maintainer. He reviews and merges contributions and resolves major decisions. Authors retain credit for their contributions.

## Open participation

Anyone can read the public repository, open an issue and propose a pull request from a fork. Participation grants no write access to the main repository. Proposals are evaluated on reasoning, consistency and consequences; neither reaction counts nor successful automated checks constitute adoption.

Major architectural choices are discussed publicly before merging. An editorial merge does not automatically ratify an experimental proposal. Requirement status must be explicit in RFCs and consistent with DECISIONS.md. A future maintainer group and evolution tracking remain open for discussion.

## Review and merging

Use a branch and a pull request targeting `main`. External contributions are reviewed by the maintainer. His own proposals remain visible in pull requests and open to objections; while he is the only maintainer, he may merge them without claiming independent approval. Unresolved discussions must receive a response before merging. Prefer squash merging to preserve one coherent change per contribution.

## Repository settings to apply

These rules describe the intended configuration. Their presence in this file does not prove that they are enabled on GitHub; the owner must verify them in Settings.

| Setting | Expected value |
|---|---|
| Owner and visibility | `m14d`, public; no organization ownership |
| Write access | Owner only initially; every invitation must be explicit |
| Default branch | `main`; pull request required, conversations resolved, successful `docs` check and branch up to date |
| Approvals | No blocking minimum while there is only one maintainer; human review of external contributions |
| Protection | Block force pushes and deletion of `main`; no routine bypass |
| Merging | Squash enabled; automatically delete merged branches in the main repository |
| Actions | Read-only token; no PR creation/approval by Actions; prior workflow approval for all outside contributors |
| Execution | GitHub-hosted runners; no secrets or personal runners for external contributions |
| Security | Enable private vulnerability reporting; check available secret scanning and push protection features |
| Community | Issues enabled, guides and templates available; wiki disabled to keep a single bilingual corpus |

Configure the required status after the workflow first succeeds so the correct check can be selected. CODEOWNERS requests review; it grants no permission and does not enforce a merge block on its own. Two-factor authentication for the owner is managed in personal account settings.

## References

- [Personal repository permissions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository)
- [Branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitHub Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
