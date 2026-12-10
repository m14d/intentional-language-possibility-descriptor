# ILPD — Feuille de route

[English](../en/ROADMAP.md)

## Objectif

Produire des spécifications suffisamment précises pour plusieurs implémentations indépendantes. La vision est définie ; les contrats détaillés restent à formaliser. Ce plan n’impose aucune échéance et n’autorise pas une implémentation.

## Conception

| Étape | Livrable | RFC / questions | Critère de sortie |
|---|---|---|---|
| C1 — Périmètre | Glossaire, statuts, acteurs, frontière de site et autorité des serveurs MCP | 0001, 0004, 0010, 0012 ; Q-01/02/03/13/16/22 | Matrice des accès et parcours de découverte sans fusion de sites |
| C2 — SOM et langage | Modèle abstrait, types, contraintes, actions, permissions, mapping MCP et grammaire | 0002, 0003, 0012 ; Q-04/05/06/07/18/23 | Exemples complets, règles non ambiguës et diagnostics attendus |
| C3 — Composition et Runtime | Plans, événements, état, concurrence, appels MCP et cycle d’action | 0005, 0006, 0008 ; Q-06/08/09/24 | États avant/après, erreurs, conservation et contrôles observables |
| C4 — Éléments et CSS | Contrats des vingt éléments, profil CSS, cascade et accessibilité | 0005, 0007, 0011 ; Q-10/11/12 | Matrices valeurs/événements/styles et parcours accessibles |
| C5 — Agent | Fournisseur, minimisation, provenance, intentions, prompts/résultats MCP et repli | 0009, 0010 ; Q-14/17/18/24 | Cas normaux, panne, contenu hostile et limites explicites |
| C6 — Conformité | Profils, fixtures, erreurs, versions et couverture exigence/scénario | Toutes ; Q-01/19/21 | Résultats positifs et négatifs reproductibles, variations permises définies |
| C7 — Faisabilité Chromium | Comparaison Blink, cœur C++, adaptateur MCP, CLion, build, IPC et isolation | 0007, 0010, 0011 ; Q-15/16/21 | Options et risques documentés, expérimentation future définie |
| C8 — Revue | Cohérence inter-RFC et périmètre du prototype | Toutes | Arbitrages discutés puis ouverture explicite du développement |

L’étude documentaire de Chromium peut informer les étapes précédentes ; elle n’autorise pas de prototype codé. Sécurité, confidentialité et accessibilité accompagnent toutes les étapes. Les deux langues sont maintenues ensemble.

## Parcours de référence

| Situation | Résultat à spécifier |
|---|---|
| Recherche puis visite de immo.example | Compatibilité revérifiée, activation après validation, pas d’import du contenu de recherche |
| Carte puis comparaison des prix par surface | Même SOM, calculs typés avec provenance, aucune donnée inventée |
| Saisie pendant une recomposition | Valeur compatible conservée et conflit explicite |
| Appel MCP à effet significatif | Validation, droits, confirmation fiable applicable et résultat vérifié |
| Outil non autorisé ou catalogue modifié | Revalidation et refus déterministe |
| URI externe dans CSS, média ou résultat MCP | Contrôle du chargement, pas d’extension implicite du périmètre |
| Première visite avec agent indisponible | Repli défini sans supposer une dernière vue valide |
| Navigation pendant une mutation | Aucun mélange de contexte ; résultat ambigu traité sans duplication automatique |

## Risques à instruire

Frontière de site trop permissive ou impraticable ; permissions déduites des déclarations d’un serveur hostile ; cascade CSS incompatible ; données partielles présentées comme exhaustives ; perte de saisie ou confirmation périmée ; fuite de données vers un fournisseur IA ou serveur MCP ; dépendance de la norme à Chromium ; conformité non reproductible.

## Après la conception

Le plan expérimental P0–P7 de RFC-0001 et RFC-0011 couvre ensuite modèle autonome, composition, rendu, interactions, agent réel, navigation et Chromium. Les sites de démonstration utilisent MCP. Les phases restent conditionnées aux arbitrages et à l’ouverture du développement.

Les licences et règles initiales de participation sont définies dans CONTRIBUTING.md, GOVERNANCE.md et les politiques communautaires. Appliquer et vérifier les réglages GitHub avant l’ouverture aux contributions ; gouvernance collective future et éventuelle démarche W3C/IETF restent à discuter. Le suivi des évolutions sera défini après le premier envoi sur Git.

## Prochaine discussion

Définir un site et ses ressources autorisées (Q-02), ainsi que la découverte et l’autorité de ses serveurs MCP (Q-22). Ce choix conditionne réseau, cartes/médias, styles, permissions et sessions.
