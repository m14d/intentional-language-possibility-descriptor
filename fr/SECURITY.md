# Politique de sécurité

[English](../en/SECURITY.md)

## Périmètre

Le projet contient des spécifications en conception et des outils documentaires. Aucun navigateur, Runtime ou serveur ILPD n'est distribué comme produit pris en charge. La revue porte sur la branche principale ; il n'existe pas de gamme de versions logicielles maintenues ni de garantie de délai de réponse.

## Discussion ou signalement privé

Les questions générales sur le modèle de menace et les exigences des RFC peuvent être discutées en issue avec des exemples fictifs. Une vulnérabilité exploitable dans les outils, une fuite de données, un secret exposé ou un problème affectant un tiers ne doit pas être publié en issue ou pull request.

Dans l'onglet **Security** du dépôt, utiliser **Report a vulnerability** si ce bouton est disponible. L'activation de ce canal fait partie des réglages exigés avant l'ouverture aux contributions. Si le bouton est absent, demander son activation dans une issue sans aucun détail sensible et attendre un canal privé. Pour un problème propre à GitHub, utiliser [GitHub Security](https://bounty.github.com/).

## Contenu utile

Indiquer les fichiers et révisions concernés, le scénario, les préconditions, l'impact, les étapes de reproduction et une correction possible. Utiliser des données fictives et des environnements autorisés. Ne pas joindre de jetons, mots de passe ni données personnelles. Le mainteneur coordonne analyse, correction et divulgation avec le rapporteur ; aucun programme de récompense n'est annoncé.

## Dépôt et automatisation

`AGENTS.md`, configurations locales et secrets ne doivent pas être suivis par Git. Le contrôle documentaire refuse certains fichiers locaux suivis mais ne remplace pas une revue des données publiées ni un détecteur de secrets. Les workflows de contribution utilisent un jeton en lecture seule, sans secret du projet et sans déploiement. Toute modification d'un workflow nécessite une revue attentive avant exécution.
