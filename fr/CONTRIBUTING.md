# Contribuer à ILPD

[English](../en/CONTRIBUTING.md)

## Objet

Le projet est conçu pour la discussion ouverte et la contribution collective. Une RFC est une proposition argumentée, soumise à critique ; une discussion n'est pas une décision. Les issues servent aux questions et propositions ; les pull requests servent à relire et intégrer les modifications. Voir la [gouvernance](GOVERNANCE.md), le [code de conduite](CODE_OF_CONDUCT.md) et la [politique de sécurité](SECURITY.md).

## Proposer une contribution

1. Décrire le besoin concret, les utilisateurs concernés et les RFC touchées.
2. Examiner les principes retenus, propositions et questions déjà documentés.
3. Présenter le choix proposé, les alternatives et leurs compromis.
4. Préciser les implications de sécurité, confidentialité, accessibilité, compatibilité et mise en œuvre.
5. Fournir des exemples et des critères de conformité observables, positifs et négatifs.
6. Mettre à jour les deux langues et les dépendances concernées.
7. Soumettre le texte à revue ; répondre aux objections avant de demander son adoption.

Les contributions peuvent porter sur la spécification, ses exemples, la terminologie, les traductions, les modèles de menace ou les scénarios de conformité. La phase de développement sera ouverte séparément.

## Structure d'une RFC

Chaque RFC contient : identifiant et titre ; statut ; résumé ou objet ; motivation ; terminologie et périmètre ; proposition technique ; exigences ; exemples ; sécurité/confidentialité et accessibilité applicables ; alternatives ; conformité ; questions ouvertes ; références. Les sections peuvent être regroupées lorsque cela améliore la lecture.

Utiliser MUST, MUST NOT, SHOULD, SHOULD NOT et MAY selon RFC 2119/8174. Un MUST dans une proposition reste une exigence candidate jusqu'à adoption. Identifier clairement les exemples non normatifs et les limites encore inconnues.

## Revue et arbitrage

Michel Dourneau (`@m14d`), mainteneur initial, arbitre les décisions majeures selon la [gouvernance](GOVERNANCE.md). Les objections sont évaluées sur leurs raisons techniques, et non sur le nombre de messages. Une proposition doit expliquer son impact sur les RFC dépendantes ; aucune contribution ne modifie silencieusement les principes.

Les noms ICE/ICL, les syntaxes et profils expérimentaux peuvent être discutés. La conservation du contexte par site, des contraintes et des permissions doit être évaluée dans chaque proposition.

## Langues et attribution

Maintenir les mêmes fichiers et identifiants dans `fr/` et `en/`. Traduire les exigences, exemples, réserves et questions, pas seulement les résumés. En cas de divergence, ouvrir une question et faire relire les deux versions.

Les diagrammes du [guide visuel](VISUAL-GUIDE.md) sont des sources Mermaid modifiables dans Markdown. Conserver les mêmes nœuds, branches et échanges dans les deux langues, traduire les libellés et fournir une explication textuelle. Préciser le statut des mécanismes représentés et les RFC concernées. Vérifier la syntaxe Mermaid et le rendu lors d'une modification : le contrôle documentaire Python ne vérifie pas ce rendu.

L'auteur initial du projet peut être identifié séparément des auteurs et contributeurs d'une RFC. Ne créditer que des contributions effectivement identifiées et ne pas assimiler attribution, approbation et propriété exclusive.

## Préparation du dépôt

Le corpus présente directement son état de conception : pas de dates éditoriales, de changelog ni de récit des corrections avant le premier envoi sur Git. Le suivi des évolutions sera défini ensuite. Cette règle n'interdit pas de spécifier le versionnement technique des documents ILPD ou du protocole.

Les exemples utilisent des domaines réservés et des données fictives. Ne pas annoncer d'approbation IETF/W3C, Chromium ou MCP. Les propositions de standardisation et publications de versions restent soumises à une décision explicite du responsable.

## Première contribution sur GitHub

1. Lire les RFC concernées et rechercher une issue existante. Pour un choix majeur, ouvrir d'abord une issue avec le modèle « RFC proposal / Proposition de RFC » ; une correction simple peut aller directement en pull request.
2. Cliquer sur **Fork** pour créer une copie sous votre compte. Aucun accès en écriture au dépôt principal n'est nécessaire.
3. Cloner votre fork, créer une branche dédiée et modifier les fichiers FR/EN correspondants. Remplacer `YOUR_USERNAME` dans l'exemple ci-dessous par votre identifiant GitHub.
4. Vérifier le diff, ajouter seulement les fichiers voulus à Git puis exécuter `python3 tools/check_docs.py`. Ne jamais forcer l'ajout d'un fichier ignoré.
5. Créer un commit décrivant le résultat, pousser votre branche et ouvrir une pull request vers `m14d/intentional-language-possibility-descriptor`, branche `main`. Remplir le modèle et relier l'issue.
6. Répondre aux commentaires et ajouter les corrections sur la même branche. Le mainteneur réalise la fusion après revue ; les contrôles automatiques ne valent pas adoption d'une RFC.

```sh
git clone https://github.com/YOUR_USERNAME/intentional-language-possibility-descriptor.git
cd intentional-language-possibility-descriptor
git remote add upstream https://github.com/m14d/intentional-language-possibility-descriptor.git
git switch -c docs/clarify-site-boundary
```

Une fois les modifications effectuées, remplacer les chemins d'exemple par les fichiers réellement concernés :

```sh
git diff
git add fr/RFC-0004-PROTOCOL.md en/RFC-0004-PROTOCOL.md
python3 tools/check_docs.py
git diff --cached
git commit -m "Clarify site boundary terminology"
git push -u origin docs/clarify-site-boundary
```

Le dépôt exige Python 3.9 ou ultérieur uniquement pour son contrôle documentaire, sans dépendance Python externe. Le contrôle vérifie les fichiers FR/EN, niveaux de titres, identifiants, termes normatifs, exemples JSON, liens locaux vers les fichiers et exclusions des fichiers suivis. Il ne valide ni le sens des traductions, ni les ancres de liens, liens externes, syntaxe ILPD ou conformité d'un navigateur. Sans dépôt Git, la vérification des fichiers suivis est signalée comme non exécutée.

## Traduction et attribution

Une issue ou une discussion peut être rédigée en français ou en anglais. Si vous ne pouvez pas traduire la modification, ouvrez une pull request en brouillon et demandez de l'aide ; la fusion attend la mise en cohérence des deux langues. Les termes techniques, identifiants et exemples structurés doivent rester cohérents.

Les contributions sont attribuées par Git et les pull requests. Une RFC peut préciser ses auteurs et éditeurs lorsqu'ils sont identifiés, séparément de l'auteur initial du projet. L'utilisation d'une IA ne dispense pas de relire, vérifier les sources et disposer des droits nécessaires ; signaler son usage lorsqu'il aide les relecteurs à évaluer une contribution substantielle.

## Droits de contribution

En soumettant du contenu destiné à être intégré, vous confirmez disposer des droits nécessaires et le proposez sous la licence applicable : **CC BY 4.0** pour les textes, **MIT** pour les exemples de code/données/grammaire, configurations et outils. Voir [LICENSE.md](../LICENSE.md) pour les périmètres exacts. Vous conservez vos droits ; aucune cession de copyright ni convention de contribution séparée n'est requise.

Ne pas incorporer de travail appartenant à un employeur ou à un tiers sans autorisation compatible. Conserver les attributions et licences applicables. Ne jamais déposer d'identifiants, de données personnelles ou de fichiers de configuration locaux. `AGENTS.md` est un fichier local exclu du dépôt.
