# RFC 0001 — ILPD : fondements du Web intentionnel

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0001 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |
| Navigateur expérimental | Chromium |

[English](../en/RFC-0001-ILPD.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Décrire les possibilités d'un site permet de construire plusieurs interfaces selon l'intention, tout en conservant des contraintes métier et des frontières de sécurité indépendantes de la génération.

## 1. Résumé

ILPD est un langage déclaratif destiné à décrire les possibilités d'un site Internet, plutôt qu'une interface prédéfinie. Le navigateur interprète ces possibilités à travers un Semantic Object Model (SOM). Un agent IA intégré au navigateur construit, adapte et restructure les vues en fonction de l'intention de l'utilisateur, exclusivement dans le contexte du site visité.

Les sites publient leurs ressources, leur signification, leurs actions et leurs contraintes. L'agent construit les interfaces à partir d'éléments normalisés, composables, interactifs et stylisables avec CSS. Le navigateur valide les constructions et exécute les interactions de manière déterministe.

ILPD ne requiert ni document HTML fourni par le site ni JavaScript fourni par le site. CSS est conservé comme langage de présentation. L'expérimentation vise Chromium ; la compatibilité avec les navigateurs non modifiés n'est pas acquise.

## 2. Motivation et principes

Le Web traditionnel repose sur des interfaces principalement conçues par les éditeurs. ILPD inverse cette responsabilité : le site définit ce qui est possible, l'utilisateur définit ce qu'il souhaite, l'agent construit la représentation et le navigateur garantit sa validité.

Principes fondateurs :

1. La description sémantique est indépendante de la présentation.
2. L'intention utilisateur pilote la construction et la restructuration des vues.
3. Les primitives sont normalisées, réutilisables et composables.
4. CSS assure la stylisation des éléments normalisés.
5. La navigation reste organisée par site Internet ; aucune agrégation intersites par l'agent n'est autorisée.
6. L'agent ne peut pas étendre les permissions ou inventer des capacités du site.
7. Les données, les actions métier et la validation ne dépendent pas de la mise en page générée.

### 2.1. Un même site, une expérience façonnée par chacun

> Un même site, des interfaces façonnées par les intentions de chacun.

ILPD vise à faire du site un espace de possibilités que chaque utilisateur peut explorer et organiser selon ses besoins, ses préférences et son contexte d'usage. La personnalisation porte sur les représentations, les interactions et les parcours, au-delà des couleurs ou de la disposition. L'utilisateur exprime ce qu'il souhaite accomplir ; l'agent l'aide à construire une interface adaptée, dans les limites du site.

À ressources et permissions équivalentes, deux personnes peuvent ainsi utiliser des compositions différentes d'un même site. Une même personne peut aussi faire évoluer sa vue au cours de sa visite : ses besoins du moment ne se réduisent pas à un profil permanent. Le site conserve sa cohérence sémantique et métier tout en permettant plusieurs manières de comprendre ses données et d'utiliser ses possibilités.

Sur un site immobilier, les mêmes biens pourraient par exemple alimenter les représentations suivantes :

| Intention exprimée | Composition possible |
|---|---|
| « Je veux voir où se trouvent les biens et leurs photos. » | Carte liée à des images et aux informations de chaque bien |
| « Je veux comparer les prix et les surfaces. » | Graphique comparatif et valeurs textuelles avec leurs unités |
| « Je veux affiner mes critères au clavier. » | Formulaire avec libellés accessibles, ordre de navigation cohérent et résultats textuels |

Ces exemples supposent que les données et capacités nécessaires sont disponibles et autorisées. Adapter la vue ne modifie à elle seule ni les données sources, ni leur signification, ni les contraintes et permissions applicables. Une modification métier reste une action déclarée et contrôlée selon [RFC-0008](RFC-0008-RUNTIME.md) et [RFC-0012](RFC-0012-MCP.md). Les informations et confirmations obligatoires restent accessibles, quelle que soit la composition.

Cette ambition prolonge la séparation entre SOM et présentation ; elle ne fixe aucun mécanisme de profilage ou de persistance des préférences. Son évaluation rejoint les critères P2, P4 et P5 : produire des vues pertinentes pour des intentions différentes à partir d'un même SOM, puis adapter la composition sans perdre les états utiles compatibles. Voir aussi les parcours D3 et D4 du [guide visuel](VISUAL-GUIDE.md).

## 3. Conventions et statut des exigences

Les principes retenus et les mécanismes candidats sont distingués dans [DECISIONS.md](DECISIONS.md). Les exigences formulées dans une section proposée restent candidates. La syntaxe des exemples n'est pas une grammaire normative.

## 4. Terminologie et responsabilités

| Concept | Responsabilité |
|---|---|
| ILPD | Langage de description des possibilités du site |
| SOM | Représentation sémantique validée des ressources, types, actions, relations et contraintes |
| SiteContext | Contexte isolé d'une navigation vers un site |
| Agent | Compréhension de l'intention et production d'un plan de composition |
| ICE | Intentional Composition Engine : construction et modification des vues (nom proposé) |
| ICL | Intentional Composition Language : représentation interne des instructions (nom proposé) |
| Composition Tree | Arbre des instances de présentation, interaction et composition |
| CSS | Stylisation et mise en page des instances normalisées |
| Runtime | États, événements, liaisons, validation et exécution des actions |
| Renderer | Affichage et restitution multimodale |

## 5. Navigation et protocole

### 5.1. Périmètre du site

Le navigateur MUST permettre la navigation vers un site Internet compatible SOM. La recherche Internet MUST porter sur des sites compatibles, et non sur la constitution d'une page composite à partir de plusieurs sites.

Une fois le site ouvert, l'agent MUST NOT collecter des données ou possibilités auprès d'autres sites. Une navigation vers un autre site MUST constituer un changement de contexte explicite et isolé. Les résultats d'un moteur de recherche servent à découvrir des destinations, pas à alimenter les vues d'un site visité.

Chaque onglet dispose d'un contexte de navigation isolé ; les règles de partage de session et d'historique seront spécifiées ultérieurement. Une origine (schéma, hôte, port) constitue la frontière de sécurité initiale proposée. Le traitement des sous-domaines et CDN reste à décider ; par défaut expérimental, les ressources et actions hors origine sont refusées. Un lien externe déclaré peut proposer une nouvelle navigation, sans fusion de contextes.

### 5.2. Transport et découverte (proposition)

ILPD réutilise les infrastructures Internet existantes : DNS, HTTP(S), TLS et transport sous-jacent. Les capacités métier distantes sont exposées par des serveurs MCP, en remplacement des liaisons directes aux endpoints applicatifs classiques. MCP ne remplace ni le SOM ni les contrôles du navigateur. La conformité SOM est une exigence applicative, distincte du protocole de transport. Voir [RFC-0012](RFC-0012-MCP.md) pour le périmètre validé et les détails encore proposés.

- Découverte expérimentale : `GET /.well-known/ilpd`.
- Format de document proposé : `application/ilpd` ; extension `.ilpd`.
- Le manifeste annonce la version ILPD/SOM, l'identité, le point d'entrée et les capacités.
- Le navigateur vérifie la version, le type et la conformité du document avant activation.
- Une réponse non compatible est refusée pour la navigation ILPD ; aucun basculement automatique vers HTML.
- Les médias, feuilles CSS et réponses de données n'ont pas besoin d'être eux-mêmes des documents SOM, mais MUST être référencés et autorisés par le contexte validé.

Le type MIME et le chemin de découverte sont des conventions expérimentales non enregistrées. Les mécanismes de négociation de version, de redirection et de découverte seront précisés dans une RFC dédiée.

### 5.3. Fonctions du navigateur

La cible conserve la barre d'adresse, la recherche de sites, les onglets, l'historique, les favoris, la navigation précédente/suivante, l'actualisation, les téléchargements et le cache. L'historique SHOULD distinguer changement de site, navigation interne et changements de composition, afin de restaurer un contexte sans mélanger les sites.

## 6. Modèle sémantique (SOM)

Le SOM MUST décrire au minimum :

- l'identité et la version du site ;
- les ressources et leurs références autorisées ;
- les types, unités, cardinalités et significations des données ;
- les possibilités, actions et paramètres ;
- les relations entre ressources et les contraintes ;
- les références aux styles CSS du site.

Le SOM n'impose pas de vue ni de mise en page. Des métadonnées sémantiques et de provenance aident l'agent à choisir une représentation pertinente. Le navigateur conserve un SOM validé, distinct du Composition Tree produit par l'agent. Le modèle sémantique peut comporter des relations en graphe ; il ne se limite pas à une structure arborescente.

## 7. Modèle des éléments normalisés

### 7.1. Présentation

| Primitive | Sélecteur CSS proposé | Rôle |
|---|---|---|
| Image | `image` | Images, illustrations, schémas |
| Video | `video` | Vidéos, animations et flux |
| Audio | `audio` | Son, voix, musique et flux audio |
| Chart | `chart` | Courbes, histogrammes et visualisations de données |
| Text | `text` | Informations textuelles structurées |
| Map | `map` | Cartographie et informations géographiques |

Ces six primitives ont le même statut. Chacune MUST pouvoir être utilisée seule, plusieurs fois, ou conjointement avec toute autre primitive. Une même ressource peut alimenter plusieurs instances différentes. Audio est une primitive multimodale et ne requiert pas une représentation visuelle permanente.

### 7.2. Interaction et formulaires

| Primitive | Sélecteur proposé | Rôle |
|---|---|---|
| Input | `input` | Saisie typée simple |
| TextArea | `textarea` | Saisie multiligne |
| Select | `select` | Sélection simple ou multiple |
| Checkbox | `checkbox` | Choix booléen ou multiple |
| Radio | `radio` | Choix exclusif |
| Button | `button` | Déclenchement d'une action |
| Slider | `slider` | Sélection d'une valeur dans un intervalle |
| Switch | `switch` | Activation ou désactivation |
| DatePicker | `datepicker` | Saisie de date |
| TimePicker | `timepicker` | Saisie d'heure |
| FilePicker | `filepicker` | Sélection explicite de fichiers |
| Label | `label` | Libellé et association accessible à un contrôle |

Les contrôles MUST pouvoir être utilisés dans un formulaire ou indépendamment. Les primitives de présentation MAY exposer des capacités de sélection : zone d'image, intervalle vidéo ou audio, point ou période de graphique, texte éditable, position ou zone cartographique. Une telle capacité MUST être explicitement prise en charge par le Runtime.

### 7.3. Composition

| Primitive | Sélecteur proposé | Rôle |
|---|---|---|
| View | `view` | Conteneur de compositions, y compris d'autres vues |
| Form | `form` | Conteneur de contrôles, état de saisie et soumission |

La composition MUST autoriser imbrication, répétition, association, alignement, superposition, synchronisation, déplacement et redimensionnement. Une vue peut être vide, contenir un seul élément ou plusieurs. Le moteur impose des limites de taille, profondeur et coût de rendu.

### 7.4. Contrat commun (proposition)

Chaque instance possède un identifiant unique dans sa composition, un type normalisé, une référence de source le cas échéant, des métadonnées sémantiques, un état, des capacités, des relations et des contraintes. Elle expose un nom de sélecteur, des classes et états stylisables ainsi qu'une représentation accessible. L'identifiant d'une instance est distinct de celui de la ressource qu'elle représente.

## 8. Construction intentionnelle

L'agent MUST pouvoir produire une nouvelle vue non prévue par l'éditeur et modifier une vue existante. Il travaille sur un SOM validé et les seules ressources du SiteContext courant. Il ne dispose pas d'un accès réseau arbitraire, ni d'une exécution de code arbitraire.

Chaîne proposée :

| Étape | Entrée / sortie |
|---|---|
| Planification | Intention utilisateur, SOM et état courant → instructions de composition candidates |
| Validation | Instructions → types, sources, permissions et contraintes vérifiés |
| Composition | Plan validé → Composition Tree candidat et état compatible |
| Présentation | Arbre, CSS et état du Runtime → rendu et interactions |

### 8.1. Opérations proposées

`CREATE`, `COMPOSE`, `TRANSFORM`, `DERIVE`, `GROUP`, `CONNECT`, `SYNCHRONIZE`, `FILTER`, `SORT`, `MOVE`, `RESIZE`, `REMOVE`, `UPDATE`.

Ces opérations portent sur la représentation et les données dérivées ; `REMOVE` ne supprime pas une ressource serveur. L'exécution d'une action métier obéit à un contrat distinct. Le plan MUST être validé avant application ; en cas d'échec, la dernière composition valide est conservée.

L'agent MAY déduire une courbe à partir de valeurs temporelles et numériques, une carte à partir de coordonnées ou une synthèse textuelle à partir de ressources disponibles. Les calculs déterministes sont exécutés par le moteur ; les synthèses générées sont identifiées comme telles. L'agent MUST NOT présenter une information inventée comme une donnée du site.

### 8.2. État et interactions

Le Runtime MUST conserver les états pertinents lors des recompositions : saisie, sélection, filtres, lecture multimédia, zoom et position lorsque les éléments restent compatibles. Il assure les liaisons de données et la propagation des événements sans solliciter systématiquement le modèle IA. Les relations sont typées, validées et limitées pour prévenir les cycles non contrôlés.

## 9. CSS : stylisation et disposition

CSS est conservé. ILPD MUST NOT imposer un langage cosmétique propriétaire. Les éléments normalisés MUST être stylisables individuellement, par classe, identifiant, type et état. La composition et les styles sont séparés du SOM.

Le profil CSS initial proposé couvre couleurs, typographie, tailles, marges, espacements, bordures, arrière-plans, disposition Flexbox/Grid, positionnement, visibilité, media queries, variables et états usuels. Les animations, transitions et propriétés avancées pourront être étendues progressivement. La liste effective des propriétés prises en charge devra être documentée et testée.

Origines proposées pour les déclarations ordinaires, de la moins prioritaire à la plus prioritaire : styles du navigateur, du site, de l'agent et de l'utilisateur. La sémantique de la cascade, notamment `!important`, les couches et la spécificité, doit être définie précisément. La sécurité, l'accessibilité et les contraintes obligatoires ne doivent pas être contournables par le CSS.

Exemple de CSS ILPD :

```css
:root { --accent: #2563eb; --radius: 8px; }
view { display: grid; gap: 12px; padding: 16px; }
chart, map, image, video { border-radius: var(--radius); }
text { font-size: 16px; line-height: 1.5; }
input, select, textarea { padding: 12px; border: 1px solid #888; }
button { background: var(--accent); color: white; }
input:invalid { border-color: #dc2626; }
@media (prefers-color-scheme: dark) {
  view { background: #111827; color: white; }
}
```

Les sous-éléments des cartes, graphiques et lecteurs (axes, séries, légendes, marqueurs, commandes) devront être normalisés. Des sélecteurs tels que `chart::axis` ou `map::marker` sont des extensions éventuelles, non des fonctionnalités CSS existantes.

Le moteur MUST contrôler les chargements de ressources initiés par CSS et empêcher les accès hors contexte, l'exfiltration et le masquage des informations ou commandes de sécurité obligatoires.

## 10. Actions métier et formulaires

Une possibilité d'action MUST annoncer son identifiant, sa description, les paramètres typés, les contraintes, le résultat et un mécanisme d'exécution autorisé. Les types peuvent inclure String, Integer, Decimal, Boolean, Enum, Date, Time, Email, Password, Money, Area, GeoPoint, File et Collection.

L'agent choisit les contrôles selon la sémantique des paramètres et le contexte, sans modifier les règles de validation. Un paramètre Money borné peut être représenté par une saisie numérique ou un curseur. Le contrôle n'est pas la donnée ; plusieurs contrôles peuvent partager un même état typé.

Le Runtime MUST vérifier les types, unités, valeurs, contraintes et permissions avant la soumission. Le serveur MUST assurer sa propre validation et autorisation métier. Les opérations sensibles ou ayant des effets significatifs MUST passer par une confirmation fiable, indépendante d'une interface générée trompeuse. Les secrets ne sont pas transmis par défaut à l'agent ; la sélection de fichiers reste explicite.

## 11. Exemple de document ILPD (syntaxe illustrative)

```rust
application RealEstate {
    stylesheet: "/site.css"
    mcp_server: "https://immo.example/mcp"

    entity Property {
        id: UUID
        title: String
        price: Money<EUR>
        surface: Area<M2>
        location: GeoPoint
        photos: Collection<Image>
        description: Text
    }

    possibility SearchProperties {
        description: "Rechercher des biens immobiliers"
        parameters {
            budget: Money<EUR> { min: 50000, max: 1000000, required: true }
            location: GeoPoint
            garden: Boolean
        }
        action {
            protocol: MCP
            tool: "search_properties"
            returns: Collection<Property>
        }
    }
}
```

Une intention « Trouve-moi des maisons et montre leur emplacement et leur prix » pourrait générer une vue associant formulaire, carte, images et textes. Une seconde intention « Compare les prix au mètre carré » pourrait remplacer une partie de la composition par un graphique calculé à partir du prix et de la surface, sans changer de site ni perdre les critères saisis.

Aucune vue n'est déclarée dans cet exemple. La syntaxe et les identifiants de types sont indicatifs. `mcp_server`, `protocol` et `tool` illustrent une liaison candidate : le choix MCP est validé, leur grammaire ne l'est pas. Le navigateur vérifie la destination, le catalogue, les schémas et les droits avant tout appel. Le serveur MCP conserve sa propre validation métier.

## 12. Sécurité et accessibilité

- Le SOM et ses ressources sont des entrées non fiables, même si leur structure est valide. Le contenu d'un site ne peut pas se substituer aux instructions ou permissions du navigateur.
- L'agent reçoit un accès borné au contexte ; le moteur applique les autorisations indépendamment de ses décisions. Les accès réseau, redirections, CSS et médias sont contrôlés.
- Les données sensibles sont minimisées avant tout appel à un modèle distant ; le choix d'un fournisseur IA et les règles de confidentialité restent ouverts.
- Les instructions de composition ne sont jamais exécutées comme du code arbitraire. Leur validation porte sur types, références, limites de ressources et actions autorisées.
- Les contrôles et médias doivent exposer une sémantique accessible : libellés, navigation clavier, focus, alternatives textuelles, sous-titres ou transcriptions si disponibles.
- Les demandes ambiguës ou non réalisables sont signalées ; aucune possibilité inexistante n'est inventée.
- Le Runtime fournit un comportement de repli utilisable si l'agent est indisponible. Le contenu de la dernière composition valide est préservé lorsque possible.

## 13. Architecture logicielle envisagée

| Module | Responsabilité |
|---|---|
| language | lexer, parser, validation |
| som | types, ressources, possibilités, relations |
| network | transport, découverte, SiteContext, protocole |
| search | indexation et recherche de sites compatibles |
| agent | résolution d'intention, planification, fournisseurs de modèles |
| composition | ICE, ICL, fabrique d'éléments, composition de vues, validation |
| style | intégration CSS, cascade, validation |
| runtime | états, événements, binding, formulaires, actions |
| rendering | six primitives de présentation et contrôles |
| security | isolation, permissions, politique de ressources |
| browser | intégration Chromium |
| tests | unitaires, intégration, conformité, sécurité |
| examples | sites de démonstration |
| rfc | spécifications du projet |

C++ est le langage confirmé de l'implémentation de référence ; CLion doit être pris en charge. Chromium est le navigateur expérimental. Le choix du standard C++, du système de build, de l'API de modèle IA et des bibliothèques reste ouvert.

Le moteur de style et de mise en page de Blink est étroitement lié à ses structures de document. La réutilisation de CSS sans HTML classique exige une étude de faisabilité. Deux pistes sont à comparer : adaptation native de Blink à des nœuds ILPD ou arbre de rendu interne adapté à Blink, sans exposer de documents HTML aux sites. Le choix n'est pas arrêté ; la présence éventuelle d'un DOM technique interne doit être décidée séparément de la syntaxe publique ILPD.

## 14. Plan expérimental et critères d'acceptation

| Étape | Résultat vérifiable |
|---|---|
| P0 — Spécification | Formaliser le SOM, les types, les primitives et les contrats de composition |
| P1 — Modèle autonome | Parser un document de test, rejeter un document invalide, produire un SOM |
| P2 — Composition | Construire deux vues distinctes à partir du même SOM, dont une primitive répétée |
| P3 — Rendu et CSS | Afficher les six primitives, composer plusieurs instances, appliquer et modifier une feuille CSS |
| P4 — Interaction | Générer un formulaire à partir d'une action, valider la saisie et préserver l'état lors d'une recomposition |
| P5 — Agent | Produire et valider un plan pour une intention nouvelle, sans catalogue de vues prédéfinies |
| P6 — Navigation | Découvrir deux sites compatibles, en visiter un, refuser un site non compatible et empêcher l'agrégation intersites |
| P7 — Chromium | Intégrer le chargement et le rendu ILPD dans un navigateur Chromium expérimental |

Ces étapes constituent un ordre de travail proposé, pas une échéance ni une garantie de faisabilité. Les tests de sécurité et d'accessibilité accompagnent chaque étape. Un premier prototype peut employer un agent simulé pour tester les contrats avant de connecter un modèle réel ; la validation finale de P5 exige un véritable agent.

## 15. Questions ouvertes et futures RFC

| Sujet | Décision attendue |
|---|---|
| Grammaire ILPD | Syntaxe formelle, types, versionnement et messages d'erreur |
| SOM | Schéma normatif, relations, ressources, provenance et contraintes |
| Protocole | Découverte, recherche de sites, profil MCP, bootstrap, versions, réponses et redirections |
| Frontière de site | Origines, sous-domaines, CDN et navigation externe |
| Primitives | Contrats, états, événements et sous-éléments stylisables |
| CSS | Profil supporté, cascade, extensions, intégration Blink |
| ICL / ICE | Représentation des plans, opérations, validation et transactions de composition |
| Runtime | État, synchronisation, formulaires, actions et confirmations |
| IA | Fournisseur, contexte, confidentialité, repli et performance |
| Chromium | Stratégie native, build, isolation, rendu et accessibilité |

## 16. Hors périmètre de cette RFC fondatrice

La grammaire complète, les détails d'implémentation de Chromium, l'authentification, les transactions complexes, les standards publics et l'interopérabilité entre navigateurs feront l'objet de travaux ultérieurs. Le projet ne vise pas l'agrégation de contenu intersites ni la conversion automatique de sites HTML en SOM. Aucun nouveau protocole de transport n'est nécessaire à ce stade.

## 17. Décisions fondatrices

- Nom : ILPD — Intentional Language Possibility Descriptor.
- Navigateur cible : Chromium pour les expérimentations.
- Modèle : SOM et composition par agent IA selon l'intention utilisateur.
- Navigation : un site à la fois, uniquement compatible SOM ; pas d'agrégation intersites.
- Présentation : Image, Video, Audio, Chart, Text, Map ; instances indépendantes et combinables.
- Interaction : formulaires et contrôles normalisés, intégrables aux vues et aux primitives multimodales.
- Stylisation : CSS conservé pour les éléments normalisés.
- Accès métier : serveurs MCP en remplacement des endpoints applicatifs directs sous contrôle du navigateur et du Runtime.
- L'interface est construite et restructurée par l'agent, pas imposée par un document HTML classique.

Les noms techniques secondaires, la syntaxe, les conventions réseau, la cascade proposée et l'ordre du prototype restent à ratifier.

---

> Le site décrit ses possibilités. L'utilisateur exprime son intention. L'agent construit la vue. CSS la stylise. Le navigateur en garantit la validité.

## Alternatives et compromis

Des pages fixes simplifient le rendu mais ne satisfont pas la construction intentionnelle. Une agrégation générale de sources ne respecte pas le périmètre par site. Ces options ne répondent pas aux objectifs retenus.
