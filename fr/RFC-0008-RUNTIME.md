# RFC 0008 — Runtime, état, formulaires et actions

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0008 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0002](RFC-0002-SOM.md), [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0010](RFC-0010-SECURITY.md).
[English](../en/RFC-0008-RUNTIME.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Les interactions doivent rester fiables et utilisables sans solliciter un modèle à chaque événement ; la validation métier ne peut dépendre de l'IA.

## 1. Objet
Le Runtime assure les interactions déterministes, sans requérir un appel IA pour chaque événement. Il conserve l'état du SiteContext, valide les saisies, exécute les actions déclarées et applique leurs résultats. Le serveur reste responsable de la validation et de l'autorisation métier.

## 2. État typé et liaisons
Séparer les données d'origine en lecture seule, les données dérivées, les états d'interface, les brouillons de formulaire et les résultats d'action. Les secrets sont conservés dans un compartiment dédié. Les champs ont des identifiants stables et des types, indépendants du widget. Plusieurs contrôles compatibles peuvent lire ou écrire un même état selon des liaisons autorisées. La propagation des événements est bornée, avec détection de cycles et ordre reproductible.

Événements candidats : `change`, `select`, `focus`, `blur`, `submit`, `play`, `pause`, `seek`, `zoom`, `error`. Ils portent une source, une valeur typée et une révision de contexte. Les événements obsolètes ou hors contexte sont rejetés.

## 3. Formulaires
À partir des paramètres d'une possibilité, l'agent construit un Form ou des contrôles autonomes. Le Runtime contrôle la valeur requise, les types, les bornes, les unités, les énumérations et les contraintes interchamps. Les erreurs sont associées aux champs et accessibles. Un formulaire invalide ne soumet pas ; les champs valides restent saisis. Une recomposition conserve les brouillons compatibles par identifiant de paramètre, et non par position du contrôle.

Un FilePicker exige une sélection utilisateur. Un Password utilise un contrôle sécurisé ; le secret n'est ni injecté dans le contexte IA ni inscrit dans l'historique ou le CSS. Les champs inconnus ou les contraintes incompatibles ne sont pas silencieusement convertis.

## 4. Exécution d'une action métier
Une action déclarée possède identifiant, paramètres, résultat, liaison au serveur et à l'outil MCP autorisés et classification de ses effets. Le transport MCP reste sous contrôle du navigateur. Les métadonnées du site sont vérifiées ; une action non classée est traitée avec prudence. Le Runtime contrôle la révision, le contexte, la permission et la validation avant tout accès réseau.

```text
Idle → Editing → Validating → AwaitingConfirmation (si nécessaire)
     → Submitting → Succeeded | Failed | Cancelled
```
La confirmation des actions sensibles doit présenter les paramètres significatifs dans une UI fiable du navigateur. Les opérations non idempotentes ne sont pas relancées automatiquement après un résultat réseau ambigu ; la stratégie d'idempotence serveur reste à définir. Aucun résultat n'est affiché comme réussi avant réponse valide. L'annulation réseau ne garantit pas l'annulation d'une transaction serveur.

## 5. Réponse et recomposition
Les résultats sont validés contre leur type SOM et associés à l'action et au contexte qui les a produits. Une réponse tardive d'un contexte fermé est ignorée. L'agent peut proposer une nouvelle vue à partir du résultat autorisé. Le Runtime conserve les saisies et états compatibles (sélection, lecture, zoom). Une modification de schéma invalide explicitement les valeurs incompatibles.

## 6. Tests
RUN-01 : générer une saisie Money dans deux contrôles liés ; RUN-02 : rejeter valeur hors bornes sans requête serveur ; RUN-03 : recomposition sans perte de brouillon ; RUN-04 : confirmation native obligatoire pour une action sensible ; RUN-05 : réponse tardive d'un autre contexte ignorée ; RUN-06 : échec réseau sans faux succès ni double mutation ; RUN-07 : secret absent des prompts, logs et états exportables ; RUN-08 : interaction carte/graphique sans IA.

## 7. À décider
Contrat exact des événements, gestion de la concurrence, expressions interchamps, authentification et session, idempotence, gestion du streaming, persistance des brouillons, actions locales, politique de confirmation et budgets de propagation.

## 8. Exécution MCP proposée

Avant l'appel, rapprocher la possibilité SOM, l'outil disponible, les schémas, le contexte et les droits courants ; les annotations de l'outil ne constituent pas une autorisation. Après l'appel, distinguer panne réseau, erreur de protocole, erreur métier et résultat typé valide. Une erreur MCP ne doit pas être injectée comme une donnée métier normale.

L'identité du serveur, de l'outil et des arguments doit rester liée à la confirmation applicable. Le traitement d'un changement de catalogue, des continuations, abonnements, erreurs et mutations ambiguës fait partie du profil à définir. Le Runtime peut exécuter un appel déjà lié sans consulter de nouveau l'IA. MCP ne fournit pas à lui seul l'idempotence métier. Voir [RFC-0012](RFC-0012-MCP.md), critères MCP-01 à MCP-12.

## Alternatives et compromis

Un état attaché au contrôle est simple mais fragile lors d'une recomposition. Un état métier indépendant facilite la conservation au prix de règles explicites de liaison et de conflit.
