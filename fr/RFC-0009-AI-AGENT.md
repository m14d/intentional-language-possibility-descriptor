# RFC 0009 — Agent IA et compréhension de l’intention

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0009 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0002](RFC-0002-SOM.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0010](RFC-0010-SECURITY.md).
[English](../en/RFC-0009-AI-AGENT.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

L'agent doit créer des représentations inédites tout en restant borné par les capacités du site, la confidentialité et les validations du navigateur.

## 1. Objet
L'agent intégré au navigateur interprète l'intention et construit des plans de composition ou d'adaptation à partir du SOM du site courant. Il ne dispose ni d'un accès Internet arbitraire, ni de droits supérieurs à ceux du navigateur. L'utilisateur demeure maître de la navigation et des actions sensibles.

## 2. Entrées et sorties
Entrées autorisées : intention utilisateur, SOM validé (ou sous-graphe pertinent), capacités et types du moteur, composition actuelle, préférences d'interface, état non sensible et données explicitement autorisées. Sortie : plan structuré ICL proposé (RFC-0006), CSS candidat (RFC-0007), demande de clarification ou explication d'impossibilité. Un modèle ne transmet jamais directement une requête réseau ni ne modifie l'état privilégié.

## 3. Pipeline proposé
`IntentResolver → CapabilityResolver → ConstructionPlanner → PlanValidator → ICE → Runtime/Renderer`.
L'agent distingue les demandes de présentation, d'analyse, de navigation et d'action métier. Une intention nouvelle doit pouvoir produire une vue non prédéfinie. Lorsqu'une ressource manque ou qu'un calcul est impossible, il indique la limite et ne substitue pas une source externe.

Exemple : une ressource contient des dates, des prix, des surfaces et des coordonnées. L'agent peut choisir une courbe d'évolution, une carte et un texte. Le Runtime calcule les ratios avec unités et gère les valeurs absentes ; le modèle peut expliquer les résultats, mais ne fabrique pas les observations.

## 4. Contrat fournisseur
Une interface indépendante du modèle reçoit un contexte filtré et retourne un résultat structuré. Les fournisseurs locaux et distants sont envisageables ; aucun n'est imposé. Un fournisseur distant ne doit recevoir que le minimum nécessaire et avec une politique utilisateur explicite. Secrets, mots de passe et fichiers privés ne sont pas transmis par défaut. L'envoi technique à un fournisseur IA autorisé n'est pas une permission de recherche intersites.

## 5. Sécurité et fiabilité
Les textes, images, transcriptions, descriptions et ressources SOM sont non fiables et peuvent contenir des tentatives d'injection. L'agent n'en tire pas de permissions. La politique de sécurité est appliquée hors modèle. Les plans sont validés, limités en taille et coût, et les erreurs retournées sous forme structurée ; les tentatives de correction sont bornées. Les synthèses générées sont identifiées comme telles avec leurs sources disponibles.

## 6. Expérience et repli
Afficher un état de génération sans bloquer les interactions existantes ; permettre l'annulation ; conserver la dernière vue valide. En cas d'indisponibilité, permettre une composition minimale déterministe à partir des ressources et contrôles normalisés. Les actions déjà liées peuvent continuer si elles sont valides. Une recomposition doit préserver les états utiles. Les demandes ambiguës susceptibles de changer des données exigent une clarification ou confirmation appropriée.

## 7. Évaluation
AI-01 : générer deux compositions inédites pour deux intentions sur le même SOM ; AI-02 : nouvelle intention non couverte par un gabarit ; AI-03 : refuser une demande d'information absente sans agréger ailleurs ; AI-04 : ignorer une injection dans un texte du site ; AI-05 : plan invalide conservant la vue ; AI-06 : panne du modèle avec repli ; AI-07 : aucun secret dans le contexte fournisseur. Mesurer conformité des plans, satisfaction de l'intention, fidélité des données, latence, coût et taux d'échec. Les seuils restent à fixer sur corpus reproductible.

## 8. À décider
Fournisseurs et modalités locales/distantes, schéma exact des demandes, stratégies de planification et réparation, contexte maximum, politique de confidentialité, mesures et corpus d'évaluation. Un agent simulé sert aux tests du moteur mais ne prouve pas l'intelligence du prototype.

## 9. Capacités métier via MCP

L'agent travaille sur les possibilités SOM liées aux serveurs MCP autorisés du site, pas sur un ensemble libre de connecteurs externes. Il prépare les arguments et demandes d'action ; le Runtime contrôle puis transmet les opérations. Les prompts, descriptions et résultats MCP sont des contenus non privilégiés. Leur origine MCP ne protège pas contre l'injection.

Un fournisseur de modèle et un serveur MCP métier ont des responsabilités distinctes ; le choix MCP ne sélectionne aucun fournisseur IA et n'autorise aucun partage de données supplémentaire. Les outils ne remplacent ni les règles SOM ni la composition intentionnelle. Voir [RFC-0012](RFC-0012-MCP.md).

## Alternatives et compromis

Un modèle local limite les transferts mais dépend des ressources de l'appareil ; un modèle distant impose un contrat de données. Le fournisseur ne doit pas définir les capacités métier ou les permissions.
