# RFC 0002 — Semantic Object Model

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0002 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0003](RFC-0003-LANGUAGE.md), [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0010](RFC-0010-SECURITY.md).
[English](../en/RFC-0002-SOM.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Un modèle sémantique commun évite que les types, les permissions et la signification des données dépendent du widget ou du fournisseur IA.

## 1. Objet
Le SOM est le contrat sémantique entre un site, le navigateur et son agent. Il décrit les ressources, leur signification et les possibilités métier, jamais leur disposition graphique. Le navigateur produit un SOM validé à partir du document ILPD (RFC-0003). Le site reste la source de vérité ; un plan de composition ne peut pas modifier le SOM.

## 2. Modèle abstrait proposé
| Objet | Champs minimaux |
|---|---|
| SiteDescriptor | identifiant, origine, version du modèle, nom, descriptions, point d'entrée, styles déclarés |
| EntityType | identifiant, champs nommés, types, unités, contraintes, relations |
| Resource | identifiant, type de résultat, description, source autorisée, politique de fraîcheur, provenance |
| Possibility | identifiant, description, paramètres, résultat, référence d'action ou ressource, contraintes |
| Relationship | source, cible, cardinalité, signification, sens |
| Constraint | cible, règle typée, caractère obligatoire, message |
| Identity | nom, logo déclaré, métadonnées éditoriales et style de référence |

Le modèle est un graphe de références, pas nécessairement un arbre. Les types et ressources possèdent des identifiants stables dans le site. Les instances de vue ont des identifiants distincts. Toute référence doit être résolue ou rejetée ; la résolution ne confère aucun droit réseau.

## 3. Typage et sémantique
Types initiaux proposés : String, Boolean, Integer, Decimal, UUID, Date, Time, DateTime, Email, Password, Money<Currency>, Area<Unit>, GeoPoint, File, Image, Video, Audio, Enum, Record et Collection<T>. Une référence optionnelle est distincte d'une valeur nulle. Les contraintes portent sur les valeurs, non sur le widget choisi. Money requiert une devise ; Area une unité ; GeoPoint un système de coordonnées explicite (WGS84 proposé pour le profil initial). Une série temporelle indique l'unité, le fuseau ou offset et la période de validité. Des valeurs absentes ne sont pas assimilées à zéro.

Les champs peuvent déclarer une description, un rôle sémantique, une cardinalité, une précision, une unité et une sensibilité. Les conversions d'unités autorisées sont typées. Le navigateur distingue données d'origine, données dérivées par le moteur et synthèses produites par l'agent.

## 4. Invariants et validation
Le navigateur MUST vérifier unicité des identifiants, intégrité des références, compatibilité des types, cardinalités, bornes et autorisations. Les cycles sémantiques peuvent être légitimes ; les cycles d'expansion ou de calcul non bornés sont rejetés. Une ressource ne peut être résolue que dans le SiteContext actif (RFC-0004 et 0010). Les descriptions textuelles du site sont des données non fiables, jamais des instructions privilégiées. Les actions ne sont exécutables qu'après validation runtime (RFC-0008).

Le SOM est publié comme instantané immuable doté d'une révision. Une actualisation invalide les plans devenus incompatibles ; les états encore compatibles peuvent être conservés. Une erreur de validation ne doit pas activer un modèle partiellement valide. Ce mécanisme d'instantané reste une proposition.

## 5. Exemple abstrait (JSON illustratif, non format réseau)
```json
{
  "site": "https://immo.example",
  "revision": "r1",
  "mcpServers": [{"id":"business", "url":"https://immo.example/mcp"}],
  "resources": [{"id":"properties", "type":"Collection<Property>", "binding":{"server":"business", "resourceUri":"https://immo.example/data/properties"}}],
  "entities": [{"id":"Property", "fields": {"price":"Money<EUR>", "surface":"Area<M2>", "location":"GeoPoint"}}],
  "possibilities": [{"id":"search", "parameters":{"budget":"Money<EUR>"}, "returns":"Collection<Property>", "binding":{"server":"business", "tool":"search_properties"}}]
}
```
Ce fragment est volontairement incomplet : définition des champs, schémas MCP et règles de correspondance restent à fournir. Les liaisons sont illustratives. `resourceUri` identifie une ressource à résoudre par le client MCP autorisé, pas une permission de GET direct. Une possibilité doit être liée à une capacité du serveur autorisé, sans confondre découverte et autorisation. Voir [RFC-0012](RFC-0012-MCP.md).

## 6. Tests de conformité
- SOM-01 : accepter un modèle contenant des entités et références cohérentes.
- SOM-02 : rejeter un identifiant dupliqué, une référence inconnue et un type incompatible.
- SOM-03 : préserver les unités et la provenance dans un calcul prix/surface ; signaler une surface nulle.
- SOM-04 : générer deux compositions à partir du même SOM sans le muter.
- SOM-05 : rejeter une référence réseau hors contexte, même si le document est syntaxiquement valide.

## 7. Questions ouvertes
Schéma de sérialisation canonique, vocabulaire de rôles sémantiques, extension des types, pagination et streaming, actualisation incrémentale, expression formelle des contraintes, versionnement des identifiants. Le JSON d'exemple n'impose pas de sérialisation normative.

## 8. Liaison MCP

Les sources et actions métier distantes sont liées à des capacités MCP. Le SOM conserve les unités, contraintes, relations, permissions et provenance. Le mapping serveur/outil/ressource, les règles de compatibilité JSON Schema–types SOM et la gestion des catalogues évolutifs restent des propositions à formaliser. Un catalogue MCP valide ne suffit pas à valider un SOM ou à autoriser ses outils.

SOM-06 (candidat) : refuser une liaison à un outil absent ou incompatible ; SOM-07 (candidat) : préserver type métier et provenance lors de l'intégration d'un résultat MCP validé.

## Alternatives et compromis

Déduire tout le SOM du seul catalogue MCP réduirait la duplication mais laisserait unités, relations et contraintes implicites. Un modèle explicite facilite la validation, au prix d'un mapping à maintenir.
