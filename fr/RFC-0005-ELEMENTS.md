# RFC 0005 — Éléments normalisés et formulaires

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0005 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0002](RFC-0002-SOM.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0008](RFC-0008-RUNTIME.md).
[English](../en/RFC-0005-ELEMENTS.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Des contrats d'éléments communs rendent les interfaces générées composables, stylisables et accessibles sans imposer une vue fixe au site.

## 1. Objet
Tous les éléments sont normalisés, instanciables, composables, stylisables par CSS et accessibles. Les sites décrivent leurs possibilités et types ; le navigateur et l'agent choisissent les instances. Une ressource peut alimenter zéro, une ou plusieurs instances. Les identifiants de ressource et d'instance sont distincts.

## 2. Contrat commun proposé
Chaque Element expose `id`, `type`, `source?`, `semanticRole?`, `classes`, `state`, `capabilities`, `constraints`, `accessibleName?`. Une instance appartient à un seul contexte et à un emplacement dans le Composition Tree ; plusieurs représentations d'une ressource sont des instances différentes. Le Runtime valide les capacités déclarées et supportées par le moteur. Tous les événements et valeurs sont typés.

## 3. Présentation multimodale
| Type / sélecteur | Données attendues | États / interactions proposés |
|---|---|---|
| Image / image | image référencée, dimensions, alternative textuelle | loading, ready, error, zoom, sélection de zone |
| Video / video | flux ou fichier, durée si connue, sous-titres | play, pause, seek, ended, time, intervalle |
| Audio / audio | flux ou fichier, durée si connue, transcription | play, pause, seek, volume, intervalle |
| Chart / chart | séries numériques typées, axes, unités, labels | sélection, zoom, filtre, période |
| Text / text | texte structuré, langue, provenance | sélection, lecture, édition si autorisée |
| Map / map | coordonnées, géométries, projection, fond autorisé | déplacement, zoom, marqueur, sélection de zone |

Les six primitives sont indépendantes et peuvent coexister, être répétées, superposées ou synchronisées. Audio peut fonctionner sans surface visible permanente, avec commandes accessibles. Un graphique ne doit pas falsifier les valeurs ou masquer les unités ; une carte ne doit pas inventer des coordonnées. Les flux non disponibles affichent un état d'erreur explicite.

## 4. Interaction normalisée
| Type / sélecteur | Valeur ou rôle |
|---|---|
| Input / input | saisie typée (texte, nombre, email, secret, etc.) |
| TextArea / textarea | texte multiligne |
| Select / select | valeur ou ensemble de valeurs d'une liste |
| Checkbox / checkbox | booléen ou ensemble de choix |
| Radio / radio | choix exclusif dans un groupe |
| Button / button | action autorisée ou événement local |
| Slider / slider | nombre ou intervalle borné |
| Switch / switch | booléen |
| DatePicker / datepicker | date |
| TimePicker / timepicker | heure |
| FilePicker / filepicker | sélection de fichier par l'utilisateur |
| Label / label | libellé et association à un contrôle |

États communs : enabled/disabled, focus, required, valid/invalid, pending. Le type du contrôle ne modifie pas le type ni les contraintes du paramètre métier. Les contrôles peuvent être utilisés hors d'un formulaire (filtre, zoom, sélection). Les primitives multimodales peuvent aussi émettre une valeur de saisie typée si cette capacité est supportée.

## 5. Composition
`View` (`view`) contient des éléments ou d'autres vues. `Form` (`form`) regroupe un état de saisie et une action ou opération locale. La cardinalité est de zéro à plusieurs enfants. Les formulaires imbriqués avec soumission ambiguë sont refusés dans le profil initial proposé. Une vue peut contenir plusieurs formulaires indépendants. Les labels sont associés à leur contrôle, indépendamment de la disposition visuelle.

## 6. Accessibilité et contrat CSS
Navigation clavier, focus prévisible, nom accessible, rôles, états, messages de validation et alternatives multimédias sont obligatoires quand applicables. Les lecteurs exposent des commandes accessibles. Un tableau de correspondance des propriétés CSS par élément sera fourni (RFC-0007). Les pseudo-éléments de graphiques, cartes et médias ne sont pas encore normalisés.

## 7. Tests
EL-01 : afficher chacune des six primitives seule ; EL-02 : une vue avec les six et deux Chart alimentés par la même source ; EL-03 : synchroniser une sélection Map avec un Chart ; EL-04 : construire un formulaire avec contrôles compatibles et le recomposer sans perdre la saisie ; EL-05 : clavier, focus et noms accessibles ; EL-06 : erreur média et ressource indisponible ; EL-07 : CSS appliqué par type, classe et état.

## 8. Questions ouvertes
Contrats complets d'événements, formats multimédias, graphiques et cartographie, sous-éléments stylisables, tableaux et listes (compositions de Text/View ou futures primitives), contrôles avancés et capacités de sélection multimodale.

## 9. Sources MCP

Les données métier des éléments proviennent de capacités MCP validées par le Runtime ([RFC-0012](RFC-0012-MCP.md)). Une réponse MCP ne crée pas directement un élément ni une permission. Les URI de médias retournées sont contrôlées avant chargement ; leur mode de transport reste à spécifier. Les contrôles et les événements locaux conservent leurs contrats indépendants de MCP.

## Alternatives et compromis

Un petit ensemble de primitives composables réduit le nombre de contrats ; des contrôles spécialisés peuvent améliorer certains usages. Toute primitive supplémentaire doit justifier sa sémantique et ses exigences d'accessibilité.
