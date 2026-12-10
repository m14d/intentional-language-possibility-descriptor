# ILPD — Questions ouvertes

[English](../en/OPEN-QUESTIONS.md)

Les questions ci-dessous sont soumises à discussion. Leurs pistes et critères ne sont pas des décisions. Voir [DECISIONS.md](DECISIONS.md) pour le socle retenu et [ROADMAP.md](ROADMAP.md) pour l’ordre de travail.

## Q-01 — Statuts, exigences et conformité

**RFC :** 0001 ; toutes.

Distinguer principes retenus, exigences candidates, options et maturité. Quels acteurs évaluer : document, site, serveur, navigateur, Runtime, agent, moteur de recherche ? Une exigence forte ne devient pas automatiquement adoptée.

**Critère de clôture :** Chaque exigence du premier profil a un statut, un acteur, un résultat observable et un cas de test. Séparer conformité déterministe et qualité de l’intention.

## Q-02 — Définition d’un site et frontière technique

**RFC :** 0001, 0002, 0004, 0010, 0012.

Origine exacte ou autorité sémantique avec délégations ? Définir sous-domaines, CDN, cartes, redirections, portée des chemins/méthodes/paramètres, révocation et non-transitivité. Une ressource autorisée n’est pas nécessairement une nouvelle destination. Une même origine ne rend pas tout destinataire sûr.

**Critère de clôture :** Matrice autorisé/refusé/nouvelle navigation et contrôles à l’exécution, avec deux sites hostiles. Origine unique reste une proposition.

## Q-03 — Recherche et compatibilité SOM

**RFC :** 0001, 0004.

Qui construit l’index, avec quelles versions, preuves et durées de validité ? Traiter manifestes mensongers, résultats périmés, authentification, indisponibilité et HTML. Définir ce qui est indexable sans agréger les données métier.

**Critère de clôture :** Contrat de recherche, portée de validation et revérification à la visite. Refuser un site devenu incompatible sans promettre une conformité permanente.

## Q-04 — Grammaire ILPD et évolution technique

**RFC :** 0001, 0003.

Définir lexique, séparateurs, commentaires, échappements, encodage, types paramétrés, champs/propriétés, déclarations d’actions et extensions. L’EBNF actuelle ne couvre pas entièrement les propriétés comme returns: Collection<Property>. Faut-il un format canonique distinct ?

**Critère de clôture :** Grammaire non ambiguë, diagnostics et exemples positifs/négatifs cohérents. Distinguer version du langage, protocole et document.

## Q-05 — Schéma SOM, types et révisions

**RFC :** 0002, 0003, 0006, 0008.

Définir Action, Permission, Capability et leurs relations avec Possibility/Resource ; distinguer primitive Text et type de donnée, définir GeoRegion. Préciser null/absent/optionnel, décimaux, unités, devises, fuseaux, égalité et identifiants. Articuler instantanés, données, droits, pagination et streaming.

**Critère de clôture :** Modèle abstrait indépendant de la sérialisation, invariants et compatibilité. Un changement de devise ne conserve pas silencieusement une ancienne valeur.

## Q-06 — Actions, autorisation et effets sensibles

**RFC :** 0001, 0002, 0008, 0010, 0012.

Qui classe les effets si le serveur ment ? Séparer annonce du site, permission navigateur et autorisation métier serveur. Lier confirmation à origine/serveur/outil/arguments/révision. Traiter fichiers, expiration, sessions, révocation et résultats réseau ambigus.

**Critère de clôture :** Contrat d’action, politique de confirmation et cas de refus ; pas de double effet automatique après coupure. Déclarer les limites des garanties sur le serveur distant.

## Q-07 — Expressions et données dérivées

**RFC :** 0002, 0003, 0006, 0008.

Quel langage borné pour filtres, agrégations, conversions et contraintes interchamps ? Définir précision, absences, division par zéro, tri, cycles et budgets. Distinguer synthèse IA et calcul. Un filtre porte-t-il sur une page chargée ou toute la collection ?

**Critère de clôture :** Même entrée et mêmes règles donnent mêmes résultats typés et provenance. Signaler surface nulle et collection partielle.

## Q-08 — ICE/ICL et composition

**RFC :** 0001, 0006, 0009.

Adopter ces noms et un langage séparé, ou commencer par un schéma de commandes ? Définir COMPOSE/GROUP, TRANSFORM/DERIVE, racine implicite, relations ajoutées, champs modifiables, plans complets/diffs, atomicité et chargements asynchrones.

**Critère de clôture :** Plans avec résultats attendus, refus des révisions obsolètes et échecs partiels. Aucun appel métier implicite ni confusion entre retirer une vue et supprimer une ressource.

## Q-09 — État, événements et concurrence

**RFC :** 0005, 0006, 0008.

Définir payload, ordre, réentrance, propagation, cycles et annulation. Résoudre une saisie utilisateur concurrente avec un plan préparé plus tôt. Quels états survivent à REMOVE/CREATE, changement de type, navigation, rafraîchissement et fermeture ?

**Critère de clôture :** Matrice conserver/migrer/invalider, retour utilisateur en cas de perte, limites de persistance et exclusion des secrets. Une dernière vue valide ne conserve pas des droits révoqués.

## Q-10 — CSS : profil, origines et cascade

**RFC :** 0001, 0007, 0011.

Définir propriétés, sélecteurs, héritage, pseudo-classes, parties et erreurs. La priorité ordinaire utilisateur au-dessus du site proposée diffère de CSS ; l’origine IA n’est pas une origine standard. Comparer origines/couches existantes et extension ; préciser !important, animation et transitions.

**Critère de clôture :** Algorithme déterministe et table de conflits site/agent/utilisateur. chart::axis, map::marker et video::controls restent expérimentaux. Expliciter les écarts au standard.

## Q-11 — Contrat des vingt éléments

**RFC :** 0005, 0006, 0007, 0008.

Définir valeurs, états, événements, capacités, contraintes, enfants permis, erreurs et CSS pour six présentations, douze interactions et deux conteneurs. Préciser imbrication, formulaires, Radio, FilePicker, graphiques, projections, codecs et flux.

**Critère de clôture :** Fiche par élément et exemples indépendants, répétés, liés et invalides. Tables/listes et contrôles avancés ne deviennent pas des primitives sans décision.

## Q-12 — Accessibilité et restructuration

**RFC :** 0001, 0005, 0006, 0007, 0009, 0011.

Choisir un profil vérifiable : ordre logique/visuel, clavier, focus, annonces, libellés, erreurs, contraste, mouvement, zoom, langues et alternatives de cartes/graphiques/médias. Prévoir l’usage sans affichage.

**Critère de clôture :** Parcours clavier et technologies d’assistance, état stable durant recomposition et sortie de secours si une alternative manque. « Accessible » seul n’est pas un verdict.

## Q-13 — Découverte, HTTP et navigation

**RFC :** 0001, 0004, 0008, 0010.

Définir manifeste, racine, négociation/versions, méthodes, statuts, MIME, erreurs, redirections, cache et HTTP local. La navigation candidate ne doit ni activer prématurément ses ressources ni réutiliser les droits du mauvais contexte.

**Critère de clôture :** Machines d’états avec droits, erreurs et restauration, fixtures de messages, historique site/route/composition, téléchargements et annulation. Indépendance normative de Chromium.

## Q-14 — Agent, confidentialité et connaissances

**RFC :** 0009, 0010, 0012.

Quelles données reçoit un modèle local/distant, avec quel consentement, rétention, journalisation et budget ? Distinguer savoir général de compréhension et faits utilisés dans une vue ; l’absence de recherche externe ne garantit pas la fidélité.

**Critère de clôture :** Contrat fournisseur, classification, provenance, cas d’injection et fuite, corpus d’intentions inédites et seuils. Contrôle hors modèle ; aucun fournisseur imposé.

## Q-15 — HTML, JavaScript et Chromium

**RFC :** 0001, 0004, 0010, 0011.

Distinguer format public sans HTML/JS requis, contenu exécutable interdit, éventuelle navigation HTML séparée et DOM interne. Comparer Blink natif/arbre technique, frontières C++, adaptateurs, IPC et processus.

**Critère de clôture :** Comparaison CSS/layout/accessibilité/sécurité/maintenance ; plateforme, révision, CLion/build et politique de mise à jour à choisir. Pas d’expérimentation codée avant ouverture de la phase.

## Q-16 — Isolation complète et sécurité

**RFC :** 0004, 0007, 0008, 0009, 0010, 0011, 0012.

Examiner réseau indirect, ressources déclarées hostiles, URL spéciales, services locaux, sessions, stockage, caches, mémoire modèle et onglets. Définir quotas et révocation. Protéger l’UI privilégiée ne prouve pas l’impossibilité de dessiner une imitation dans le contenu.

**Critère de clôture :** Menaces, frontières, médiateurs, cas de refus, limites mesurables et garanties réalistes. Ce que l’utilisateur peut authentifier doit être explicite ; les prompts ne suffisent pas.

## Q-17 — Mode dégradé et contrôle utilisateur

**RFC :** 0001, 0008, 0009.

Que faire dès la première visite si aucun agent ni vue précédente n’est disponible ? Le rendu minimal déterministe est-il obligatoire ? Comment figer une vue, corriger une intention et annuler une recomposition sans annuler fictivement une action serveur ?

**Critère de clôture :** Scénarios de première visite et panne, maintien des interactions valides, état visible et travail préservé sans conserver de permissions invalides.

## Q-18 — Provenance, fraîcheur et observabilité

**RFC :** 0002, 0006, 0008, 0009, 0010, 0012.

Définir origine, temps d’observation/publication/chargement, fraîcheur, chaîne de calcul, synthèse générée et incertitude. Diagnostiquer une vue erronée sans exposer de secrets ni mêler des sites dans les traces.

**Critère de clôture :** Provenance inspectable, limites de complétude, révisions et traces filtrées. Distinguer informations déclarées et vérifiées ; une moyenne de page n’est pas celle de la collection entière.

## Q-19 — Conformité et interopérabilité

**RFC :** Toutes.

Transformer les scénarios en entrées, préconditions, résultats, erreurs, acteurs et profils. Définir tolérances de rendu et variations entre agents ; des vues différentes peuvent être également conformes.

**Critère de clôture :** Corpus portable grammaire/SOM/actions/navigation/état/CSS/MCP/sécurité, avec couverture exigence → scénario. Évaluer séparément la qualité IA.

## Q-20 — Gouvernance, licences et publication

**RFC :** README, CONTRIBUTING.

Le socle de contribution, les licences CC BY 4.0/MIT et le rôle du mainteneur initial sont définis dans CONTRIBUTING.md, GOVERNANCE.md et LICENSE.md. Restent à discuter la gouvernance collective future, le suivi des évolutions après le premier envoi sur Git et une éventuelle démarche de standardisation. Distinguer ouverture d’un dépôt et standardisation officielle.

**Critère de clôture :** Processus d’évolution et de gouvernance collective discuté et accepté ; toute démarche W3C/IETF ou communication externe distincte fait l’objet d’une décision explicite.

## Q-21 — Version, transport et extensions MCP

**RFC :** 0004, 0011, 0012.

Quelle version minimale et quelle compatibilité ? Streamable HTTP sur HTTPS est candidat. Définir capacités facultatives, extensions, métadonnées et cycle de vie sans mélanger les mécanismes incompatibles.

**Critère de clôture :** Profil explicite et matrice support/refus. Aucun repli implicite vers une API métier directe.

## Q-22 — Bootstrap et autorité des serveurs MCP

**RFC :** 0001, 0002, 0004, 0010, 0012.

Comment découvrir le SOM et le serveur sans cercle ? Comparer manifeste HTTP et SOM servi par MCP ; préciser nombre de serveurs, délégations et identités. Séparer serveur métier, fournisseur IA et serveur d’autorisation.

**Critère de clôture :** Parcours initial/externe, domaines, redirections et credentials vérifiés avant appel. Ne pas importer automatiquement les connecteurs personnels globaux.

## Q-23 — Correspondance SOM–MCP et données

**RFC :** 0002, 0003, 0005, 0008, 0012.

Définir liaisons tool/resource, types métier/JSON Schema, schémas absents ou contradictoires, résultats structurés, pagination, fraîcheur et provenance. Comment transporter CSS, médias et fichiers volumineux ? Une URI reçue n’est pas une permission.

**Critère de clôture :** Données et contraintes préservées, erreurs explicites, aucun fait inventé pour satisfaire le type attendu.

## Q-24 — Exécution et sécurité MCP

**RFC :** 0006, 0008, 0009, 0010, 0012.

Définir catalogues périmés, révocation, annulation, réponses tardives, demandes supplémentaires, appels répétés, erreurs et idempotence. Les annotations ne valent pas autorisation ; des serveurs distincts peuvent exposer les mêmes noms d’outils.

**Critère de clôture :** Scénarios MCP-01 à MCP-12, matrice d’autorité et contrôles contre fuites, accès locaux non autorisés et confusion de serveur, indépendamment des prompts.

## Références et discussion

La question CSS s’appuie sur [CSS Cascade, ordre et origines](https://www.w3.org/TR/css-cascade-5/#cascade-sort). Les sources MCP sont regroupées dans [RFC-0012](RFC-0012-MCP.md). Les autres points constituent des problèmes de conception du projet, et non des défauts démontrés d’un logiciel existant.

Commencer par Q-02 et Q-22. Toute réponse doit être reportée dans les RFC concernées et leurs traductions, avec motivations, alternatives et critères de conformité.
