# RFC 0010 — Sécurité, isolation et confidentialité

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0010 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0004](RFC-0004-PROTOCOL.md), [RFC-0007](RFC-0007-CSS.md), [RFC-0008](RFC-0008-RUNTIME.md), [RFC-0009](RFC-0009-AI-AGENT.md), [RFC-0011](RFC-0011-CHROMIUM.md).
[English](../en/RFC-0010-SECURITY.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Des contenus de site et des sorties de modèle structurellement valides peuvent rester hostiles ; les garanties doivent être appliquées hors du modèle.

## 1. Modèle de menace
Entrées non fiables : manifestes, documents ILPD, SOM, données, médias, CSS, réponses réseau, texte et sorties IA. Menaces principales : injection d'instructions, exfiltration, confusion d'origine, action non autorisée, tromperie visuelle, déni de service, parseur ou décodeur compromis. TLS protège le transport, pas la fiabilité du contenu.

## 2. Frontières
Le SiteContext porte l'identité d'origine et les autorisations. Dans le profil initial proposé, toute ressource hors origine est refusée par défaut. Le navigateur vérifie chaque requête et chaque redirection, y compris CSS, cartes, polices, médias et données. L'agent ne peut pas fusionner plusieurs sites ou demander un accès direct à une URL. Les index de recherche sont séparés du contexte des sites. Les caches, données et permissions sont partitionnés par contexte/origine selon une politique à préciser.

## 3. Contrôle d'accès
Les ressources, actions, fichiers et capacités sont contrôlés par un médiateur déterministe. Une permission est limitée à une origine, un contexte et une opération ; ni le site ni le modèle ne peuvent se l'octroyer. Toute requête est validée au moment de l'exécution, pas seulement lors de la génération du plan. Les secrets et jetons ne figurent pas dans les instructions de composition, logs ou prompts. Les permissions ne traversent pas implicitement une navigation.

## 4. IA et contenu hostile
Considérer toute description du site comme donnée. Les instructions présentes dans les ressources ne modifient pas les règles de l'agent ni les permissions. Refuser les plans non conformes ; ne jamais interpréter du code arbitraire. Isoler les fournisseurs IA, filtrer les données et offrir un contrôle explicite du partage avec un modèle distant. Une synthèse doit distinguer contenu source et contenu généré.

## 5. Actions et interfaces fiables
Les actions sensibles et les demandes de fichiers passent par des contrôles du navigateur non stylisables par le site. Les confirmations indiquent l'origine, la nature de l'action et les paramètres significatifs. Le CSS et la composition ne peuvent recouvrir ou imiter de manière privilégiée ces contrôles, ni déclencher une action serveur cachée. Toute permission peut être révoquée selon la politique du navigateur.

## 6. Ressources et résilience
Conserver l'isolation des processus de Chromium lorsque possible ; traiter parseur, décodeurs, moteur de style et rendu dans des frontières adaptées. Borner taille de document, profondeur, références, temps de calcul, mémoire, nombre de requêtes et débit de flux. Refuser les entrées malformées, tester par fuzzing et rendre les erreurs non sensibles. Un échec garde la dernière composition valide ou une vue native de refus. Les valeurs concrètes des limites restent à mesurer.

## 7. Tests et revue
SEC-01 : injection par texte SOM et CSS ; SEC-02 : ressources et redirections inter-origines bloquées ; SEC-03 : plan IA tentant une action non déclarée ; SEC-04 : secret absent des traces ; SEC-05 : action sensible confirmée par UI fiable ; SEC-06 : surcharge, cycle, profondeur et document malformé ; SEC-07 : contexte fermé et réponse tardive ; SEC-08 : séparation des caches et permissions ; SEC-09 : CSS ne peut recouvrir l'interface native ; SEC-10 : aucune exécution de contenu HTML/JS fourni par le site.

## 8. Questions ouvertes
Modèle formel de permissions, isolation des processus, authentification, stockage local, traitement des URL spéciales et services locaux, gestion des identités réseau et des fournisseurs IA, politique de journalisation, reporting de vulnérabilités. Une revue de sécurité indépendante sera nécessaire avant diffusion d'un navigateur expérimental au public.

## 9. Frontière MCP

Les invariants d'isolation s'appliquent aux échanges MCP : MCP ne permet ni fusion de sites ni extension de permissions par le modèle. Aucun site ne peut faire démarrer une commande locale pour lancer un serveur MCP. Un endpoint MCP et une URI de résultat passent par le contrôle réseau, même si leur schéma est valide.

Le profil à discuter doit associer serveur, catalogue, outils, credentials, résultats et abonnements au SiteContext et à l'identité autorisée ; traiter les changements de catalogue, révocations, demandes supplémentaires du serveur, redirections et liens embarqués ; lier les confirmations à l'opération effective. Un jeton destiné à un serveur ne doit pas être transmis à un autre. Les métadonnées et indications d'effets fournies par le serveur ne prouvent pas son honnêteté.

L'autorisation MCP ne remplace pas le consentement ILPD ou la validation serveur. Les mécanismes de découverte OAuth et le fournisseur IA peuvent nécessiter des communications distinctes du périmètre des données métier, à spécifier sans créer d'exception générale. Le navigateur ne peut prouver l'absence d'agrégation effectuée en interne par un serveur distant. Voir [RFC-0012](RFC-0012-MCP.md) pour sources et scénarios adverses.

## Alternatives et compromis

Une politique exprimée uniquement dans les prompts n'apporte pas de frontière d'exécution. La médiation déterministe reste nécessaire ; le partitionnement exact des processus et permissions doit être évalué.
