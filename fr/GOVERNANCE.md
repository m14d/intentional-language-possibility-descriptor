# Gouvernance et accès au dépôt

[English](../en/GOVERNANCE.md)

## Responsabilité

Le dépôt du projet est `m14d/intentional-language-possibility-descriptor`, sous le compte personnel de Michel Dourneau (`@m14d`). Michel est l'auteur initial et le mainteneur initial. Il assure la revue, la fusion des contributions et l'arbitrage des choix majeurs. Les auteurs restent crédités pour leurs contributions.

## Participation ouverte

Tout le monde peut lire le dépôt public, ouvrir une issue et proposer une pull request depuis un fork. Participer ne donne aucun droit d'écriture sur le dépôt principal. Les propositions sont évaluées sur leur argumentation, leur cohérence et leurs conséquences ; ni le nombre de réactions ni un contrôle automatique réussi ne constituent une adoption.

Les choix architecturaux majeurs sont discutés publiquement avant fusion. Une fusion éditoriale ne ratifie pas automatiquement une proposition expérimentale. Le statut des exigences doit être explicite dans les RFC et cohérent avec DECISIONS.md. L'organisation future d'un collège de mainteneurs et du suivi des évolutions reste à discuter.

## Revue et fusion

Utiliser une branche et une pull request vers `main`. Les contributions externes sont relues par le mainteneur. Ses propres propositions restent visibles en pull request et ouvertes aux objections ; tant qu'il est le seul mainteneur, il peut les fusionner sans prétendre à une approbation indépendante. Les échanges non résolus doivent recevoir une réponse avant fusion. Privilégier une fusion squash pour conserver un changement cohérent par contribution.

## Configuration du dépôt à appliquer

Ces règles décrivent la configuration attendue. Leur présence dans ce fichier ne prouve pas qu'elles sont activées sur GitHub ; le propriétaire doit les vérifier dans Settings.

| Réglage | Valeur attendue |
|---|---|
| Propriétaire et visibilité | `m14d`, public ; aucun rattachement à une organisation |
| Accès en écriture | Propriétaire seul au départ ; toute invitation doit être explicite |
| Branche principale | `main` ; pull request obligatoire, conversations résolues, contrôle `docs` réussi et branche à jour |
| Approbations | Pas de minimum bloquant tant qu'il n'existe qu'un mainteneur ; revue humaine des contributions externes |
| Protection | Refuser force push et suppression de `main` ; aucun contournement de routine |
| Fusions | Squash activé ; supprimer automatiquement les branches fusionnées du dépôt principal |
| Actions | Jeton en lecture seule ; aucune création/approbation de PR par Actions ; approbation préalable des workflows de tous les contributeurs externes |
| Exécution | Runners hébergés GitHub ; aucun secret ni runner personnel pour les contributions externes |
| Sécurité | Activer le signalement privé des vulnérabilités ; vérifier les fonctions disponibles de détection de secrets et de protection à l'envoi |
| Communauté | Issues activées, guides et modèles accessibles ; wiki désactivé pour maintenir un seul corpus bilingue |

La règle de statut doit être configurée après un premier passage réussi du workflow pour sélectionner le bon contrôle. CODEOWNERS demande une revue ; il n'accorde pas de permission et n'impose pas de blocage à lui seul. L'authentification à deux facteurs du compte propriétaire relève de ses paramètres personnels.

## Références

- [Permissions d'un dépôt personnel](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository)
- [Protection des branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Paramètres GitHub Actions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
