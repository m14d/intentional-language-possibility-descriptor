# ILPD — Guide visuel

[English](../en/VISUAL-GUIDE.md) · [Index des RFC](README.md)

## Lire les schémas

Ce guide explique les responsabilités et les parcours du projet. Il est **informatif** : il ne crée aucune exigence, ne remplace aucune RFC et ne décrit pas une implémentation existante. Les schémas séparent les principes retenus des mécanismes proposés. Leur découpage représente des responsabilités logiques, pas des processus, bibliothèques ou threads imposés.

Chaque diagramme dispose d'une explication textuelle pour être compris sans rendu graphique. Les sources Mermaid restent dans ce document ; les deux langues conservent les mêmes identifiants de nœuds, branches et échanges. Aucun chiffre de performance n'est supposé.

| Schéma | Question illustrée | Références |
|---|---|---|
| D1 — Responsabilités | Qui décrit, décide, contrôle et affiche ? | RFC 0001, 0009, 0010, 0012 |
| D2 — Navigation | Quand un site peut-il devenir actif ? | RFC 0004, 0012 |
| D3 — Recomposition | Comment proposer une nouvelle vue sans perdre l'état utile ? | RFC 0006, 0008 |
| D4 — Interaction locale | Comment une carte pilote-t-elle un graphique sans appel IA ? | RFC 0006, 0008 |
| D5 — Action MCP | Où vérifier les arguments, droits et résultats ? | RFC 0008, 0010, 0012 |
| D6 — Isolation | Que devient une réponse du site précédent ? | RFC 0004, 0010, 0012 |
| D7 — Contribution | Comment proposer une évolution du projet ? | CONTRIBUTING, GOVERNANCE |

## D1 — Répartition des responsabilités

**Principes retenus :** le site décrit ses possibilités ; l'agent propose une représentation ; le navigateur contrôle l'exécution ; CSS stylise les éléments. Les capacités métier distantes utilisent MCP. **Proposition représentée :** la séparation des blocs ci-dessous, le format des plans et l'intégration précise du client MCP restent à discuter.

```mermaid
flowchart TD
    U["Utilisateur"] -->|"Intention"| A["Agent IA"]
    subgraph SITE["Site visité"]
        D["Description ILPD / SOM"]
        M["Serveur MCP métier"]
        C["CSS et médias déclarés"]
    end
    subgraph BROWSER["Responsabilités du navigateur"]
        V["Validation et périmètre du site"]
        S["SOM validé"]
        P["Validation du plan et du CSS"]
        R["Runtime déterministe"]
        N["Contrôle réseau et client MCP"]
        E["Style et rendu"]
    end
    D --> V
    V --> S
    S -->|"Contexte autorisé"| A
    S -->|"Types et contraintes"| R
    A -->|"Composition proposée"| P
    A -->|"Action proposée"| R
    P -->|"Composition validée"| R
    R -->|"État et éléments"| E
    R -->|"Opération validée"| N
    N -->|"Appel autorisé"| M
    M -->|"Résultat à valider"| N
    N -->|"Résultat associé au contexte"| R
    C -->|"Chargement contrôlé"| V
    V -->|"Ressources autorisées"| E
    E -->|"Interface"| U
    U -->|"Interaction déjà liée"| R
```

**Lecture :** une intention peut produire une nouvelle composition ou une demande d'action. Les interactions déjà liées rejoignent directement le Runtime. Le résultat d'un serveur passe encore par la validation avant de devenir une donnée utilisée par l'interface. L'agent ne dispose d'aucune liaison directe avec le serveur métier.

Le bloc Agent indique un rôle logique : le fournisseur peut être local ou distant, selon un contrat de confidentialité encore à définir. Un fournisseur IA distant n'est pas le serveur MCP métier. Les secrets ne font pas partie du contexte destiné au modèle. Le transport des descriptions, du CSS et des médias reste ouvert ; les flèches ne fixent aucun endpoint.

**À approfondir :** [RFC-0001](RFC-0001-ILPD.md), [RFC-0009](RFC-0009-AI-AGENT.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0012](RFC-0012-MCP.md) ; Q-02, Q-14, Q-16 et Q-21 à Q-24 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D2 — Navigation vers un site

**Principes retenus :** la recherche propose des destinations compatibles SOM ; l'utilisateur visite un site ; la compatibilité est revérifiée. **Parcours proposé :** un contexte candidat est préparé avant de remplacer le contexte actif. Le bootstrap, ses transports et l'ordre détaillé des vérifications restent ouverts.

```mermaid
flowchart TD
    U["Demande de navigation"] --> Q{"URL ou recherche ?"}
    Q -->|"URL"| D["Destination choisie"]
    Q -->|"Recherche"| I["Destinations compatibles SOM"]
    I -->|"Choix utilisateur"| D
    D --> P["Préparer un contexte candidat"]
    P --> B["Découverte et chargements contrôlés"]
    B --> V{"Description, versions et périmètre valides ?"}
    B -->|"Échec réseau"| X["Refus expliqué"]
    V -->|"Non"| X
    V -->|"Oui"| A["Activer le nouveau contexte"]
    X --> K["Conserver le contexte précédent s'il existe"]
    A --> F["Construire la vue du site"]
```

**Lecture :** une recherche aboutit au choix d'une destination. Ses résultats ne deviennent pas les données métier de la vue. La découverte peut charger les descriptions nécessaires sous contrôle du navigateur ; aucun plan ni ressource active du contexte candidat n'est exécuté avant sa validation. Un site incompatible ne devient pas actif.

Le premier chargement ne suppose pas de vue précédente à restaurer. Le repli en l'absence d'agent, les limites de validation et la preuve de compatibilité de l'index restent à spécifier. Le schéma ne choisit ni `/.well-known/ilpd` ni une ressource MCP comme bootstrap définitif.

**À approfondir :** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0012](RFC-0012-MCP.md) ; Q-02, Q-03, Q-17 et Q-22 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D3 — Construction et recomposition d'une vue

**Principes retenus :** l'agent peut créer une vue inédite ; le navigateur valide ses propositions et préserve les états utiles compatibles. **Mécanisme proposé :** plan structuré, arbre candidat, révisions et application atomique. ICE et ICL restent des noms de travail.

```mermaid
flowchart TD
    U["Intention et état autorisé"] --> A["Agent : proposer un plan"]
    A --> V{"Contexte, sources, types, limites et CSS valides ?"}
    V -->|"Non"| X["Refuser avec diagnostics"]
    V -->|"Oui"| T["Préparer une composition candidate"]
    T --> C{"Structure, liaisons et accessibilité valides ?"}
    C -->|"Non"| X
    C -->|"Oui"| S["Préparer la conservation des états compatibles"]
    S --> R{"Plan toujours applicable à l'état courant ?"}
    R -->|"Non"| X
    R -->|"Oui"| N["Appliquer la composition et l'état préparés"]
    X --> O["Conserver la dernière vue valide"]
    N --> E["Rendu de la nouvelle vue"]
```

**Lecture :** une erreur dans la proposition n'entraîne pas l'application de sa seule partie valide. Saisie, sélection, zoom ou lecture peuvent être conservés si leurs identités, types et contraintes restent compatibles. Une valeur incompatible reçoit un traitement explicite ; elle n'est pas silencieusement convertie.

Les règles de concurrence et le moment exact de transfert d'état restent à décider. Retirer un élément de la vue ne supprime pas sa ressource métier. Une recomposition et une mutation distante ne forment pas une transaction distribuée ; annuler une vue n'annule pas un effet serveur.

**À approfondir :** [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0008](RFC-0008-RUNTIME.md) ; Q-08 et Q-09 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D4 — Interaction locale sans nouvelle planification IA

**Principe retenu :** le Runtime exécute les interactions déterministes déjà liées. **Exemple proposé :** une sélection sur une carte filtre un graphique, à partir de données déjà chargées et autorisées. Le contrat exact de l'événement et de l'expression de filtrage reste à définir.

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant M as Map
    participant R as Runtime
    participant C as Chart
    U->>M: Sélectionner une zone
    M->>R: Événement de sélection typé
    R->>R: Vérifier contexte, valeur et liaison
    alt Événement invalide ou obsolète
        R-->>M: Refus expliqué, état valide conservé
    else Événement valide
        R->>R: Filtrer les données chargées dans les limites permises
        R->>C: Mettre à jour le jeu de données lié
        C-->>U: Afficher le graphique filtré
    end
```

**Lecture :** aucun appel IA ou serveur n'est nécessaire dans ce scénario. L'agent a pu construire la liaison auparavant, mais chaque changement de sélection ne déclenche pas une nouvelle planification.

Si les données chargées sont partielles, le résultat reste partiel et l'interface le signale. Obtenir d'autres données demande une lecture métier autorisée suivant le parcours MCP de D5 ; le filtrage local n'autorise aucun chargement implicite.

**À approfondir :** [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0008](RFC-0008-RUNTIME.md) ; Q-07, Q-09 et Q-10 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D5 — Exécution contrôlée d'une action MCP

**Principes retenus :** les capacités métier distantes passent par MCP ; validations et permissions sont déterministes ; le serveur contrôle ses propres règles métier. **Parcours proposé :** lier l'opération à son contexte, ses arguments et la confirmation applicable. Le profil MCP, les erreurs et l'idempotence restent à spécifier.

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant R as Runtime
    participant B as Contrôles du navigateur
    participant S as Serveur MCP du site
    U->>R: Soumettre une action déjà liée
    R->>R: Vérifier liaison SOM, arguments, contexte et droits
    alt Demande invalide
        R-->>U: Erreurs, aucun appel serveur
    else Demande valide
        opt Confirmation requise par la politique
            R->>B: Présenter l'opération et ses paramètres
            B->>U: Demander une confirmation fiable
            U-->>B: Accepter ou refuser
            B-->>R: Décision liée à l'opération
        end
        R->>R: Revalider les conditions avant envoi
        alt Refus, révocation ou opération devenue invalide
            R-->>U: Aucun appel serveur
        else Opération toujours autorisée
            R->>B: Demander la transmission MCP
            B->>B: Contrôler destination et autorisation réseau
            alt Destination refusée
                B-->>R: Refus de transmission
                R-->>U: Diagnostic
            else Destination autorisée
                B->>S: Transmettre l'opération MCP
                S->>S: Vérifier les droits et règles métier
                alt Réponse reçue
                    S-->>B: Résultat ou erreur métier
                    B-->>R: Réponse associée à l'opération
                else Réponse absente ou transport interrompu
                    B-->>R: Erreur de transport, effet éventuel inconnu
                end
                R->>R: Classer l'issue et vérifier contexte et résultat éventuel
                R-->>U: Résultat validé ou diagnostic, sans faux succès
            end
        end
    end
```

**Lecture :** la découverte d'un outil ne vaut pas autorisation. La confirmation éventuelle est présentée par une interface fiable du navigateur. Les conditions peuvent changer pendant cette confirmation ; elles sont vérifiées avant transmission. Le serveur peut encore refuser une demande acceptée par le navigateur.

Une absence de réponse ne prouve ni le succès ni l'absence d'effet serveur. Une mutation au résultat ambigu n'est pas relancée aveuglément. Un résultat malformé, une erreur métier ou une réponse d'un contexte fermé ne deviennent pas des données normales du site actif. Le message final du schéma peut donc être un diagnostic d'incertitude. Les URI retournées subissent leurs propres contrôles avant chargement.

**À approfondir :** [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0012](RFC-0012-MCP.md) ; Q-06, Q-21, Q-23 et Q-24 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D6 — Changement de site pendant un appel

**Principe retenu :** les données et permissions du site A ne sont pas transférées implicitement au site B. **Scénario proposé :** B est validé et devient actif pendant qu'une mutation de A reste sans réponse. Les stratégies d'annulation et de rapprochement métier restent ouvertes.

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant N as Navigateur et Runtime
    participant A as Serveur du site A
    participant B as Site B
    N->>A: Appel MCP autorisé dans le contexte A
    U->>N: Naviguer vers B
    N->>B: Découverte et chargement contrôlés
    B-->>N: Description candidate
    N->>N: Valider B avant activation
    alt B est refusé
        N-->>U: Refus expliqué, A reste le contexte actif
    else B est validé
        N->>N: Activer B et fermer le contexte A
        N-->>U: Présenter B avec son propre périmètre
        A-->>N: Réponse tardive de l'appel de A
        N->>N: Écarter cette réponse du contexte B
    end
```

**Lecture :** une réponse peut arriver après la navigation ; elle conserve son origine et ne modifie pas B. Si B ne peut pas être activé, le contexte A reste actif selon le parcours D2 ; une réponse de A suit alors les validations normales de ce contexte.

Fermer A ne garantit pas l'annulation d'une mutation déjà reçue par son serveur. Les éventuels mécanismes de consultation du statut et de rapprochement restent associés à l'opération d'origine. Le schéma ne fixe ni la persistance de cette opération ni une permission de consulter A depuis B.

**À approfondir :** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0012](RFC-0012-MCP.md) ; Q-02, Q-06, Q-13 et Q-24 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## D7 — Contribution à une RFC

**Processus de travail :** ce parcours reprend les guides de contribution. Il ne définit pas un protocole ILPD et n'atteste pas l'activation des protections GitHub. Les arbitrages majeurs restent discutés avec le mainteneur.

```mermaid
flowchart TD
    P["Besoin ou correction"] --> M{"Choix architectural majeur ?"}
    M -->|"Oui"| I["Issue : problème, alternatives et impacts"]
    I --> D["Discussion avec le mainteneur"]
    D --> F["Fork et branche de travail"]
    M -->|"Non"| F
    F --> T["Texte, exemples et schémas FR / EN"]
    T --> R["Pull request et contrôles documentaires"]
    R --> V{"Revue et cohérence satisfaisantes ?"}
    V -->|"Corrections nécessaires"| T
    V -->|"Oui"| A["Décision du mainteneur"]
    A -->|"Acceptée"| G["Fusion avec statut explicite"]
    A -->|"Différée ou refusée"| X["Motif expliqué dans la discussion"]
```

**Lecture :** une correction simple peut aller directement en pull request. Une traduction incomplète peut être proposée en brouillon avec une demande d'aide. La revue technique et linguistique reste nécessaire même si les contrôles automatiques réussissent. Une fusion documentaire n'adopte pas automatiquement une proposition expérimentale.

Pour modifier un schéma, mettre à jour son équivalent dans l'autre langue, l'explication textuelle et les renvois concernés. Vérifier les branches d'erreur et d'annulation aussi attentivement que le parcours nominal. Si un schéma révèle une incohérence entre RFC, ouvrir la discussion au lieu de choisir silencieusement une nouvelle règle.

**À approfondir :** [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md) et [ROADMAP.md](ROADMAP.md).
