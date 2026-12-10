# RFC 0011 — Prototype Chromium et implémentation de référence

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0011 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0010](RFC-0010-SECURITY.md).
[English](../en/RFC-0011-CHROMIUM.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Une implémentation de référence doit éprouver les contrats sans rendre la spécification dépendante du navigateur expérimental.

## 1. Objectif
Développer une implémentation expérimentale C++ d'ILPD et tester une navigation de bout en bout avec Chromium. Le langage public n'exige aucun document HTML ni JavaScript fourni par le site ; CSS reste le langage de style. Le choix de l'arbre de rendu interne n'est pas arrêté. Les navigateurs Chromium non modifiés ne sont pas réputés compatibles.

## 2. Architecture proposée
| Module | Responsabilité |
|---|---|
| language | lexer, parser, AST, validation |
| som | modèle, types, ressources, possibilités |
| network | découverte, transport, SiteContext |
| mcp | adaptateur client, catalogues et appels contrôlés |
| search | index de destinations compatibles |
| agent | compréhension, fournisseur, planification |
| composition | ICE, ICL, validation transactionnelle |
| style | intégration CSS, cascade, validation |
| runtime | états, événements, formulaires, actions |
| rendering | primitives et accessibilité |
| security | politiques et médiation |
| browser | intégration Chromium |
| tests | fixtures et tests de conformité |
| examples | deux sites de démonstration ILPD |
Ce découpage en modules est proposé. C++ est confirmé pour l'implémentation de référence, développable avec CLion. Le noyau autonome doit être testable indépendamment de Chromium. Le standard C++, le système de build autonome, les dépendances et la révision Chromium restent à choisir. L'intégration Chromium devra suivre son système de build et ses conventions, pas imposer CMake au dépôt Chromium.

## 3. Deux stratégies d'intégration à comparer
| Stratégie | Avantage | Difficulté |
|---|---|---|
| A : nœuds ILPD natifs adaptés à Blink | contrôle direct du modèle de rendu | modifications profondes du moteur, maintenance et CSS |
| B : arbre interne technique compatible Blink | réutilisation potentielle du layout, CSS et accessibilité | adaptation du Composition Tree et isolation des structures internes |

Aucune stratégie ne requiert que le site publie du HTML. La stratégie B peut utiliser un DOM technique interne ; cela reste une décision d'implémentation ouverte, pas une API publique ni un choix validé. Skia fournit des capacités de dessin, pas un moteur complet de layout ou d'accessibilité. Un prototype comparatif doit mesurer CSS, interactions, rendu et coût de maintenance.

## 4. Points d'intégration à investiguer
Navigation et chargement de document ILPD, reconnaissance du format expérimental, découverte SOM, frontière de site, réseau, adaptation Blink/style/layout, médias, surface cartographique, accessibilité, état et UI de confirmation privilégiée. L'agent produit des plans par un canal contrôlé ; les réponses ne sont pas interprétées comme scripts. Le choix des fichiers et interfaces Chromium dépendra de la révision retenue et d'une inspection du code.

## 5. Plan de développement
| Phase | Démonstration / critère de sortie |
|---|---|
| P0 | RFC et contrats versionnés, exemples et fixtures |
| P1 | CLI : parser ILPD, produire SOM, diagnostics |
| P2 | ICE : construire et modifier deux vues, valider transaction |
| P3 | Renderer : six primitives et CSS, instances multiples |
| P4 | Formulaires, état, actions autorisées et refus déterministes |
| P5 | Agent réel : intention libre vers plan valide, sans vues prédéfinies |
| P6 | Navigation : deux serveurs compatibles, refus HTML et agrégation |
| P7 | Chromium : démonstration de navigation et composition de bout en bout |

Les phases correspondent au plan fondateur. La phase actuelle reste documentaire ; une expérimentation codée exige une demande explicite ouvrant cette étape. L'étude documentaire Chromium/CSS peut alimenter les contrats. Les tests de sécurité et d'accessibilité accompagneront toutes les phases de développement.

## 6. Critères d'acceptation du prototype
Un navigateur ouvre un site SOM valide, construit une vue à partir d'une intention, affiche plusieurs éléments normalisés avec CSS, génère un formulaire, préserve les valeurs lors d'une recomposition, exécute une action autorisée et refuse une ressource hors site. Deux sites distincts sont accessibles par navigation explicite sans fusion de contextes. Une erreur de modèle, un plan invalide ou un document non compatible laisse une interface fiable. Les tests doivent fonctionner avec des données fictives et des services locaux reproductibles.

## 7. Références de travail
- Chromium : https://chromium.googlesource.com/chromium/src/
- Documentation Chromium : https://chromium.googlesource.com/chromium/src/+/main/docs/
- Blink : https://chromium.googlesource.com/chromium/src/+/main/third_party/blink/
- Skia : https://skia.org/

## 8. À décider
Révision Chromium, plateforme initiale, architecture de rendu, format des plans IPC, support média/carte, niveau du profil CSS, build reproductible, gouvernance des mises à jour et distribution. Aucune compilation Chromium ni implémentation n'a été effectuée dans cette série de RFC.

## 9. Adaptateur MCP

Prévoir un rôle de client MCP sous le contrôle du navigateur et un adaptateur isolant le domaine SOM/Runtime des détails de protocole. Le module `mcp` ci-dessus illustre cette responsabilité, sans imposer le découpage final, le SDK C++, la révision MCP ou les frontières de processus. Les futurs sites de démonstration exposeront leurs capacités métier via MCP. Les scénarios doivent couvrir catalogues, schémas, mutations, erreurs et isolation entre sites ; aucun serveur ni client n'est implémenté par cette révision documentaire. Voir [RFC-0012](RFC-0012-MCP.md).

## Alternatives et compromis

L'adaptation native de Blink et un arbre technique interne sont comparés dans cette RFC. Le choix dépend du coût de maintenance, du CSS, de l'accessibilité et des garanties d'isolation, pas de la syntaxe publique seule.
