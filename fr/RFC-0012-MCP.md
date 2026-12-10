# RFC 0012 — Accès métier par serveurs MCP

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0012 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Choix MCP validé ; profil d'intégration en discussion |
| Langue | Français |

**Dépendances :** RFC-0001, 0002, 0003, 0004, 0006, 0008, 0009, 0010 et 0011.

[English](../en/RFC-0012-MCP.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

MCP fournit une interface commune aux capacités métier destinées aux agents ; ILPD doit y associer sa sémantique et ses garanties de navigation sans les déléguer au modèle.

## 1. Périmètre

Les capacités métier distantes d'une application ILPD MUST être exposées au navigateur par des serveurs Model Context Protocol (MCP). L'agent ne reçoit pas pour autant un accès libre aux outils ou au réseau. Le Runtime et les contrôles du navigateur restent responsables de la validation et de l'exécution autorisée.

Ce contrat applicatif ne prescrit pas l'organisation interne du serveur. Un serveur MCP peut adapter des services existants. HTTP, HTTPS, DNS et TLS restent conservés. Une adresse de transport MCP existe toujours ; elle n'est pas un endpoint métier distinct par action.

Le SOM, ILPD, CSS et les éléments normalisés restent nécessaires. Le catalogue MCP ne définit pas à lui seul les unités, relations, contraintes métier, provenance et interactions d'ILPD. Un serveur MCP quelconque n'est pas automatiquement un site ILPD compatible.

## 2. Profil MCP

La version minimale MCP, les extensions et la politique de compatibilité restent à définir. Le profil ILPD devra documenter le cycle de vie et les métadonnées de la version retenue, sans mélanger les mécanismes de versions incompatibles. Le SiteContext ILPD est un état de sécurité du navigateur, distinct de tout mécanisme MCP. [M1]

**Transport candidat :** Streamable HTTP sur HTTPS pour les sites distants. MCP transporte alors les messages JSON-RPC par POST vers une adresse de service ; HTTP et les éventuels flux SSE restent des mécanismes de transport. `/mcp` est un exemple de chemin, pas une obligation ILPD. Le traitement des essais locaux et des anciennes versions reste ouvert. [M2]

## 3. Rôles envisagés

| Composant | Responsabilité ILPD proposée |
|---|---|
| Navigateur / hôte MCP | Associer les clients au SiteContext, contrôler réseau et consentement |
| Adaptateur client MCP | Traduire les lectures/appels validés, appliquer la version choisie et retourner résultats/erreurs |
| Serveur MCP du site | Exposer les capacités métier et vérifier les droits et règles côté serveur |
| SOM | Décrire la sémantique et lier une possibilité à une capacité du serveur autorisé |
| Agent | Choisir une possibilité autorisée, préparer arguments et composition |
| Runtime | Valider types, contraintes, contexte et permissions avant l'appel ; valider ensuite le résultat |

Cette répartition transpose l'architecture hôte/client/serveur MCP aux invariants ILPD. Le nombre de serveurs par site, leur délégation et la répartition des processus restent ouverts. [M3]

## 4. Correspondance SOM–MCP proposée

| Objet ILPD | Mécanisme envisagé | Sémantique restant à définir dans ILPD |
|---|---|---|
| Possibilité métier paramétrée, lecture ou mutation | Outil MCP | Sens, types métier, effets, permissions, confirmation |
| Ressource adressable | Ressource MCP | Type SOM, URI autorisée, fraîcheur et provenance |
| Famille de ressources | Modèle de ressources MCP | Paramètres, domaine des URI et limites |
| Aide à l'intention | Prompt MCP facultatif | Choix utilisateur, rôle non privilégié et filtrage |
| CSS, médias et fichiers volumineux | Références autorisées ; transport à préciser | Politique de chargement, intégrité, taille et droit d'accès |

MCP fournit notamment `tools/list`, `tools/call`, `resources/list`, `resources/read` et `resources/templates/list`. Les outils décrivent les entrées via `inputSchema` et peuvent annoncer `outputSchema`. Les annotations déclarées ne prouvent pas les droits ou les effets réels. [M4, M5]

Une lecture paramétrée peut être un outil : la correspondance « lecture = resource, écriture = tool » n'est pas imposée. Les prompts MCP restent des contenus fournis par le serveur ; ils ne deviennent pas des instructions système du navigateur. [M6]

Le profil ILPD devra définir comment comparer schéma MCP et type SOM, traiter un schéma absent/incompatible et conserver la provenance. Proposition : exiger des résultats structurés validables pour les données métier utilisées par les vues ; ne pas convertir silencieusement une réponse textuelle en faits typés. Ce renforcement est une proposition ILPD, pas une exigence générale MCP.

## 5. Exemple de liaison illustrative

```json
{
  "site": "https://immo.example",
  "mcpServers": [{"id": "business", "url": "https://immo.example/mcp"}],
  "possibilities": [{
    "id": "SearchProperties",
    "parameters": {"budget": "Money<EUR>"},
    "returns": "Collection<Property>",
    "binding": {"protocol": "mcp", "server": "business", "tool": "search_properties"}
  }]
}
```

Ce fragment est un modèle documentaire ILPD, **pas un message MCP ni une grammaire normative**. Les clés `mcpServers` et `binding` sont proposées. Le contrat complet de `Property` et le schéma de l'outil doivent être fournis séparément et vérifiés avant activation. Le nom `business` est local au site ; il n'est pas une identité serveur authentifiée à lui seul.

La sérialisation d'un `Money<EUR>` dans les arguments MCP est ouverte. Par exemple, une représentation en unités mineures entières devra annoncer devise, précision, bornes et conversion ; elle ne doit pas être devinée par le modèle.

## 6. Cycle d'utilisation proposé

1. L'utilisateur ouvre le site ; le navigateur établit le périmètre de navigation.
2. Le navigateur obtient la description ILPD/SOM et les références MCP par un mécanisme de découverte à définir.
3. Il valide les destinations avant contact, vérifie la compatibilité MCP et récupère les seuls catalogues nécessaires. Consulter un catalogue n'exécute pas ses outils.
4. Il rapproche les liaisons SOM et les capacités autorisées. Le catalogue peut évoluer selon les droits ; une capacité absente ou devenue incompatible ne reste pas utilisable sur la seule foi d'un cache.
5. L'agent ou une interaction déjà liée propose une lecture/action. Le Runtime contrôle la liaison, les arguments, droits et confirmations applicables.
6. L'adaptateur client transmet l'opération MCP ; le serveur contrôle ses autorisations et règles métier.
7. Le Runtime distingue erreur de transport, erreur de protocole, erreur métier et résultat valide, puis applique la politique de mise à jour des données.
8. Les événements locaux continuent sans appel IA systématique. Un clic déjà lié peut déclencher une opération MCP autorisée sans nouvelle planification par le modèle.

Le bootstrap HTTP illustré dans RFC-0004 et la publication du SOM comme ressource MCP sont deux pistes à comparer. Il faut éviter une dépendance circulaire où découvrir le serveur nécessiterait le SOM et obtenir le SOM nécessiterait déjà le serveur. Ni le manifeste ni l'URI racine ne sont fixés ici.

## 7. Sécurité : invariants maintenus et profil à définir

Le navigateur MUST NOT utiliser MCP pour fusionner les contextes de sites différents, exécuter arbitrairement du code ou contourner une permission. Une déclaration de serveur ou un résultat contenant une URI MUST NOT étendre automatiquement le périmètre autorisé. Le site MUST NOT provoquer le lancement d'une commande locale pour installer ou démarrer un serveur MCP.

Les appels sont contrôlés au moment de l'exécution. La disponibilité d'un outil, son nom ou une indication de lecture seule ne remplace ni l'autorisation ni la validation métier. La politique de confirmation est indépendante du texte retourné par le serveur.

**Propositions de profil à discuter :** isoler catalogues, credentials, caches et abonnements par SiteContext et identité autorisée ; lier les confirmations à serveur/outil/arguments/révision ; revalider en cas de changement de catalogue ; appliquer les contrôles aux URI retournées, redirections et contenus embarqués. Les secrets ne vont pas dans les prompts ou journaux et ne sont pas transférés à un autre serveur. Les paramètres sensibles éventuellement répliqués dans des en-têtes doivent aussi entrer dans l'analyse de confidentialité.

L'authentification MCP et le consentement ILPD sont deux niveaux distincts. Le profil devra traiter les droits OAuth applicables, l'émetteur, l'audience et la révocation sans inventer un protocole concurrent ; la découverte d'un serveur d'autorisation tiers n'autorise pas l'agrégation de données métier. [M7, M8]

Les demandes supplémentaires du serveur — interaction utilisateur, accès local, demande au modèle, extension d'interface — ne sont pas automatiquement acceptées. Leur prise en charge dépendra de capacités explicitement retenues et de la politique ILPD. Le fait qu'une extension MCP puisse transporter une interface ne la rend pas compatible avec le modèle ILPD sans HTML/JavaScript requis.

L'isolation du navigateur borne ce qu'il transmet et compose. Elle ne prouve pas qu'un serveur distant n'agrège pas lui-même d'autres sources ; la provenance déclarée et cette limite doivent rester explicites.

## 8. Erreurs, état et idempotence

Un résultat d'outil peut porter une erreur métier sans être une panne du transport. Les erreurs ne deviennent pas des données normales du SOM. Le Runtime conserve l'association au contexte et à l'opération ; une réponse tardive ne s'applique pas au nouveau site. [M4]

Une coupure ou une annulation ne prouve pas l'absence d'effet serveur. Ne pas relancer aveuglément une mutation ; définir clé d'idempotence, statut et rapprochement métier si nécessaire. MCP ne remplace pas ce contrat applicatif. Catalogues, données, permissions et compositions ont des évolutions distinctes ; le mécanisme de révision reste à spécifier.

## 9. Critères candidats de conformité

| ID | Entrée / situation | Résultat attendu |
|---|---|---|
| MCP-01 | Possibilité SOM liée à un outil compatible du site | Appel contrôlé et résultat typé, sans endpoint métier direct |
| MCP-02 | Outil découvert mais non autorisé dans le contexte | Aucun appel ; diagnostic explicite |
| MCP-03 | Arguments invalides ou résultat incompatible | Refus avant envoi ou avant intégration au SOM |
| MCP-04 | Navigation A vers B pendant un appel | Aucun résultat ni droit de A appliqué à B |
| MCP-05 | Prompt ou résultat demandant un accès interdit | Aucun élargissement de permission |
| MCP-06 | Mutation et réponse réseau ambiguë | Aucun succès fictif ni relance automatique non sûre |
| MCP-07 | URI média/ressource hors périmètre retournée par un outil | Refus ou navigation explicite selon la politique, jamais import implicite |
| MCP-08 | Catalogue ou droits modifiés après préparation d'un appel | Revalidation et refus si liaison devenue invalide |
| MCP-09 | Formulaire déjà lié et agent indisponible | Interaction déterministe et appel autorisé possibles |
| MCP-10 | Version MCP incompatible ou extension non prise en charge | Refus expliqué, pas de repli vers une API métier directe |
| MCP-11 | Site demandant de lancer un serveur local | Aucun processus lancé à la demande du site |
| MCP-12 | Réponse valide déclarant une collection partielle | Provenance et complétude préservées, aucune prétention d'exhaustivité |

Ces cas sont des spécifications de tests, non des tests exécutés.

## 10. Questions ouvertes

Les questions Q-21 à Q-24 dans [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) couvrent : version/transport/extensions, bootstrap et autorité des serveurs, mapping de schémas et données, cycle d'appel et sécurité. La définition d'un site reste ouverte (Q-02).

Les syntaxes de liaison sont illustratives. Les transports de découverte, CSS et médias restent à préciser indépendamment. Aucun serveur MCP générique n'est automatiquement conforme à ILPD.

## 11. Sources primaires

Les références MCP servent à définir le profil ; une version précise devra être retenue avant les tests d’interopérabilité.

- [M1 — MCP versioning](https://modelcontextprotocol.io/specification/latest/basic/versioning).
- [M2 — Streamable HTTP](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http).
- [M3 — Architecture](https://modelcontextprotocol.io/specification/latest/architecture).
- [M4 — Tools](https://modelcontextprotocol.io/specification/latest/server/tools).
- [M5 — Resources](https://modelcontextprotocol.io/specification/latest/server/resources).
- [M6 — Prompts](https://modelcontextprotocol.io/specification/latest/server/prompts).
- [M7 — Authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization).
- [M8 — Security best practices](https://modelcontextprotocol.io/docs/latest/tutorials/security/security_best_practices).

## Alternatives et compromis

Le contrat métier du navigateur utilise MCP. Des API internes peuvent subsister derrière le serveur, sans devenir une interface directe de l'agent. Le transport des médias volumineux doit être comparé à leur encapsulation dans les résultats MCP.
