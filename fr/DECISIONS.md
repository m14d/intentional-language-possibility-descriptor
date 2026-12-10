# ILPD — Principes retenus

[English](../en/DECISIONS.md)

Ce document expose le socle du projet. Il ne constitue pas un historique de changements et ne ratifie pas les détails expérimentaux des RFC. Les identifiants servent aux renvois entre documents.

| ID | Principe | RFC |
|---|---|---|
| D-001 | Nom du langage : ILPD — Intentional Language Possibility Descriptor. | 0001 |
| D-002 | ILPD décrit un espace de possibilités ; l’interface dépend de l’intention et n’est pas imposée par une page HTML. | 0001, 0003 |
| D-003 | Le SOM porte ressources, types, sens, relations, possibilités, actions, contraintes, permissions, capacités et provenance sans imposer de disposition. | 0002 |
| D-004 | L’agent peut créer des vues inédites, des éléments, formulaires, associations et interactions ; filtrer, trier, regrouper, transformer et dériver des données ; modifier le CSS. | 0006, 0009 |
| D-005 | Les états utiles sont préservés lors des restructurations compatibles ; les règles de migration restent à préciser. | 0006, 0008 |
| D-006 | L’utilisateur visite un site ; l’agent ne peut agréger librement des ressources de plusieurs sites. | 0004, 0010 |
| D-007 | Un changement de site est une nouvelle navigation. Le navigateur impose techniquement l’isolation indépendamment des instructions du modèle. | 0004, 0010 |
| D-008 | Conserver barre d’adresse, recherche, navigation, historique, favoris, onglets, cache, téléchargements et actualisation. | 0004 |
| D-009 | La recherche ne propose que des sites compatibles SOM ; la preuve et sa fraîcheur sont à définir. | 0004 |
| D-010 | Réutiliser HTTP, HTTPS, DNS et TLS. | 0004, 0012 |
| D-011 | Présentation : Image, Video, Audio, Chart, Text, Map, indépendants, répétables, composables, superposables et synchronisables. | 0005 |
| D-012 | Interaction : Input, TextArea, Select, Checkbox, Radio, Button, Slider, Switch, DatePicker, TimePicker, FilePicker, Label. Composition : View et Form. Les présentations peuvent aussi porter des interactions. | 0005 |
| D-013 | CSS est conservé et les éléments sont directement ciblables. Profil, cascade et sous-éléments restent à définir. | 0007 |
| D-014 | JavaScript n’est pas nécessaire au fonctionnement d’une application ILPD. La structure interne du navigateur est une question distincte. | 0003, 0011 |
| D-015 | Le Runtime gère déterministement événements, états, relations, binding, formulaires, validation, actions, permissions, synchronisation et cycle de vie. La validation ne repose jamais exclusivement sur l’IA. | 0008 |
| D-016 | L’IA ne peut exécuter arbitrairement du code ni contourner les contraintes SOM ou les permissions. | 0006, 0009, 0010 |
| D-017 | Chromium est le navigateur expérimental, C++ le langage de référence ; CLion doit être pris en charge. | 0011 |
| D-018 | La spécification et le cœur métier restent indépendants de Chromium et des infrastructures. Architecture modulaire ; hexagonal, DDD et CQRS selon leur utilité. | 0011 |
| D-019 | La phase actuelle est la conception ; le développement sera ouvert explicitement. Les échanges de conception se font en français. | 0011 |
| D-020 | Discuter les arbitrages majeurs ; distinguer principes et propositions ; maintenir cohérence, motivations, alternatives, exemples et conformité. Les syntaxes ne sont pas définitives. | 0001 |
| D-021 | Utiliser les conventions MUST, MUST NOT, SHOULD, SHOULD NOT et MAY selon RFC 2119/8174, sans confondre force et adoption. | 0001 |
| D-022 | Viser un projet public, open source et international, avec contributions et éventuelle standardisation. Le dépôt personnel cible est m14d/intentional-language-possibility-descriptor. Textes sous CC BY 4.0 ; exemples, configurations et outils sous MIT. Voir LICENSE.md et CONTRIBUTING.md. | 0001 |
| D-023 | Organiser le corpus dans fr/ et en/, avec un README anglais à la racine pour orienter les lecteurs. | 0001 |
| D-024 | Les capacités métier distantes sont exposées par des serveurs MCP, sous contrôle du navigateur et du Runtime. Le SOM conserve la sémantique ; le profil MCP reste ouvert. | 0012 |
| D-025 | Les deux langues contiennent le même corpus complet : fichiers, sections, exemples, exigences, décisions et questions correspondants. | 0001 |

## Choix encore ouverts

ICE/ICL et leurs opérations ; grammaire et sérialisation ; schéma SOM complet ; snapshots et transactions ; frontière exacte d’un site et délégations ; profil/version/transport MCP, bootstrap, mapping, extensions et nombre de serveurs ; cascade et extensions CSS ; fournisseur IA ; DOM technique, SDK, build et processus ; gouvernance collective future et démarche de standardisation. Voir [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

## Critères transversaux

- Deux vues distinctes peuvent exploiter le même SOM sans modifier ses règles métier.
- Un plan du site B ne peut accéder aux ressources ou droits du site A.
- Une recomposition conserve la saisie compatible ; une entrée invalide ne déclenche pas d’action.
- Chaque primitive est instanciable et stylisable ; les interactions peuvent être typées et liées.
- Un parcours métier utilise MCP sans script du site requis ni exécution arbitraire.

Ces critères ne fixent pas les formats, limites ni algorithmes encore ouverts et ne sont pas des tests exécutés.
