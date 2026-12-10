# RFC 0006 — Construction intentionnelle des vues (ICE / ICL)

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0006 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0002](RFC-0002-SOM.md), [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0009](RFC-0009-AI-AGENT.md).
[English](../en/RFC-0006-COMPOSITION.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Une représentation contrôlable des compositions sépare la planification probabiliste de l'application déterministe des changements d'interface.

## 1. Objet
Le moteur ICE (nom proposé) transforme un plan de l'agent en Composition Tree validé. Le SOM reste immuable. La représentation interne ICL (nom proposé) décrit les opérations de composition et les liens, non du code arbitraire. Le format de plan est indépendant du fournisseur IA.

## 2. Arbre et graphe
Un Composition Tree comprend une racine View, des vues, des formulaires et des instances normalisées. Les relations d'état et de données forment un graphe séparé. Les identifiants sont stables à travers les modifications compatibles. Un élément ne peut avoir qu'un parent structurel ; les cycles de parenté sont interdits. Les opérations portent sur un contexte, une révision du SOM et une révision de composition.

## 3. Opérations proposées
| Opération | Effet |
|---|---|
| CREATE | Créer une instance typée, liée à une ressource autorisée si nécessaire |
| COMPOSE / GROUP | Organiser des instances dans une View ou Form |
| TRANSFORM / DERIVE | Choisir une représentation ou calculer des données typées |
| CONNECT / SYNCHRONIZE | Relier des événements et des états compatibles |
| FILTER / SORT | Appliquer une transformation bornée sur des données |
| MOVE / RESIZE | Modifier placement ou contraintes de taille (CSS validé) |
| REMOVE | Retirer une instance de la composition, jamais une donnée serveur |
| UPDATE | Modifier des propriétés autorisées d'une instance |

Les transformations déterministes incluent sélection, filtre, tri, agrégation bornée et conversion d'unités permise. Une synthèse IA est distinguée d'une valeur source. Aucun calcul ne doit inventer des données manquantes.

## 4. Format de plan candidat
```json
{
  "contextId": "tab-1/site-2",
  "somRevision": "r1",
  "baseCompositionRevision": 3,
  "operations": [
    {"op":"CREATE", "id":"prices", "type":"Chart", "source":"properties", "bindings":{"y":"price"}},
    {"op":"COMPOSE", "parent":"root", "children":["prices"]}
  ]
}
```
Le fragment est illustratif ; la configuration complète d'un graphique dépend de RFC-0005. Le moteur doit vérifier que le contexte et les révisions concordent, que les sources existent et que les champs liés sont compatibles.

## 5. Transaction de composition
1. Recevoir un plan et le contexte attendu.
2. Valider schéma, opérations, références, sources, types, contraintes, limites et CSS.
3. Préparer un arbre candidat hors de la vue active ; vérifier parenté, liaisons et accessibilité minimale.
4. Effectuer un commit atomique ou refuser intégralement avec diagnostics.
5. Préserver les états compatibles (saisie, sélection, zoom, lecture) selon RFC-0008.

Le plan ne peut pas déclencher une action serveur implicite. Une opération nécessitant une action métier suit le Runtime et les autorisations. Les plans obsolètes sont rejetés ou reconstruits sur la révision actuelle, jamais appliqués aveuglément. L'annulation locale peut restaurer un instantané de composition ; elle n'annule pas une action métier déjà exécutée.

## 6. Relations intelligentes
Une liaison décrit source d'événement, transformation autorisée, cible d'état et type de valeur. Exemple : `map.selection: GeoRegion → filter(properties, region) → chart.dataset`. La propagation doit être déterministe et bornée. Un clic sur la carte ne nécessite pas un appel IA. Les opérations arbitraires, les cycles non contrôlés et les liaisons hors contexte sont refusés.

## 7. Conformité
ICE-01 : deux plans distincts pour le même SOM ; ICE-02 : deux instances d'une même ressource ; ICE-03 : plan partiellement invalide sans modification visible ; ICE-04 : état compatible préservé ; ICE-05 : refus d'une révision obsolète ou d'un cycle ; ICE-06 : filtre réactif entre carte et graphique sans IA ; ICE-07 : REMOVE ne modifie pas le serveur.

## 8. À décider
Grammaire ou schéma normatif ICL, représentation des diffs, opérations avancées, politiques de layout, expression des liaisons, budgets de calcul et profondeur, historique et annulation. ICE/ICL sont des noms de travail.

## 9. Composition et appels MCP

Les accès métier distants utilisent MCP. Un plan de composition peut référencer une possibilité SOM liée à MCP, mais ne peut contourner le Runtime pour exécuter un outil. Un commit de composition n'est pas une transaction distribuée avec le serveur MCP. REMOVE ne supprime pas une donnée métier et une annulation de vue ne compense pas une mutation distante. Voir [RFC-0012](RFC-0012-MCP.md).

## Alternatives et compromis

Un plan complet simplifie le contrôle global ; un diff peut réduire les transferts et préserver les identités. L'arbre de composition, l'atomicité et le format ICL restent des propositions à évaluer.
