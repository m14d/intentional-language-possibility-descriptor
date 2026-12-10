# RFC 0004 — Protocole, recherche et navigation par site

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0004 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0002](RFC-0002-SOM.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0011](RFC-0011-CHROMIUM.md).
[English](../en/RFC-0004-PROTOCOL.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

La découverte des capacités MCP doit rester compatible avec une navigation par site, des infrastructures Internet existantes et une isolation vérifiable.

## 1. Invariant fondamental
Le navigateur recherche des destinations compatibles SOM, puis navigue vers le site choisi. Il MUST NOT agréger les ressources de plusieurs sites. Une navigation externe change le SiteContext. Le moteur de recherche n'alimente pas la composition du site visité.

## 2. Transport et découverte (conventions expérimentales)
ILPD réutilise DNS, HTTP(S) et TLS ; la spécification réseau reste indépendante de Chromium. Les capacités métier distantes sont exposées par des serveurs MCP. Le profil de transport MCP reste à fixer ; Streamable HTTP sur HTTPS est une proposition documentée dans [RFC-0012](RFC-0012-MCP.md). Un premier profil de découverte proposé utilise `GET /.well-known/ilpd` et `Accept: application/ilpd`. Le chemin et le type MIME ne sont pas enregistrés comme standards. HTTP sans TLS est limité aux essais locaux explicitement configurés ; aucune rétrogradation automatique en HTTP.

Le manifeste annonce l'identité, les versions compatibles, le point d'entrée, les ressources et éventuellement des liens de navigation. Un document d'entrée conforme est chargé et validé avant activation. La présence d'un manifeste ou un type MIME correct ne suffit pas à prouver la conformité.

```http
GET /.well-known/ilpd HTTP/1.1
Host: immo.example
Accept: application/ilpd
```
```text
manifest {
    protocol: "ILPD"
    semantic_model: "SOM"
    root: "/ilpd/root"
    mcp_server: "https://immo.example/mcp"
}
```
Syntaxe illustrative : le bootstrap HTTP reste une piste, distincte des capacités métier MCP. Publier le SOM comme ressource MCP est une autre piste ; le lien de découverte doit éviter une dépendance circulaire. `mcp_server` et `/mcp` ne sont pas normalisés. Les codes d'erreur, versions et encodages seront spécifiés.

## 3. Machine d'états de navigation
`Idle → Discovering → Loading → Validating → Active` ; une erreur mène à `Rejected` avec motif explicite. Une nouvelle navigation est préparée indépendamment ; elle ne remplace le contexte visible qu'après validation. Aucune exécution de plan ni chargement de ressources actives avant validation du contexte. Une réponse HTML, une version non supportée ou un manifeste invalide provoque un refus ILPD, pas un rendu HTML de secours.

## 4. Ressources et frontières
Dans le profil initial proposé, la frontière proposée est l'origine exacte (schéma, hôte, port). Chaque URL, y compris les redirections, les références CSS, les tuiles cartographiques et les médias, est contrôlée par le navigateur. Les ressources brutes (images, audio, vidéo, CSS, données) peuvent avoir leur propre type MIME ; elles doivent être déclarées dans le contexte SOM et autorisées. Le navigateur peut refuser ou proposer une navigation externe explicite ; il n'importe pas son contenu dans le contexte courant. CDN, sous-domaines, authentification fédérée et délégations restent ouverts ; aucun accès implicite.

## 5. Recherche de destinations
Un index de sites découvre des manifestes et vérifie leur conformité. Il peut indexer nom, descriptions, catégories, capacités annoncées et date de vérification. La réponse de recherche contient des destinations, non des ressources à fusionner. L'utilisateur choisit une destination, ou approuve une navigation proposée. Le navigateur revérifie le site à la visite. Le crawler respecte les politiques d'accès applicables ; aucun contenu privé n'est indexé par défaut. Un index local de deux sites de test suffit au MVP.

## 6. Navigation habituelle
Barre d'adresse (URL ou requête de recherche), onglets isolés, favoris, retour/avance, actualisation, téléchargements et cache. L'historique différencie navigation, route interne et composition. Le retour doit restaurer le contexte correct sans réutiliser les permissions d'une autre origine. Les téléchargements sont explicites, contrôlés et ne constituent pas une exécution.

## 7. Tests
NET-01 : découverte de deux origines de test, sélection de l'une ; NET-02 : refus d'un site HTML et d'une version inconnue ; NET-03 : blocage d'une ressource ou redirection vers l'autre origine ; NET-04 : navigation explicite vers la seconde origine et absence de mélange des données ; NET-05 : cache séparé, erreur réseau et annulation de navigation ; NET-06 : acceptation d'un média autorisé non SOM.

## 8. À décider
Format du manifeste, inscription IANA éventuelle, règles de recherche et indexation, cache et révalidation, méthodes et codes HTTP, URL de route interne, autorisations de délégation et politique de sessions. Références de conception : RFC 9110 (HTTP), RFC 8615 (well-known URI), RFC 6454 (origine).

## 9. Accès MCP dans le contexte du site

Le navigateur contacte uniquement les serveurs autorisés pour le site courant ; il ne réutilise pas automatiquement un catalogue global de connecteurs personnels. La découverte des outils/ressources ne les autorise pas à elle seule. La version MCP, le bootstrap, les droits et les schémas sont vérifiés selon un profil à définir. Les identités MCP ne remplacent pas le SiteContext ; plusieurs serveurs par site et leurs délégations restent ouverts.

Les liens retournés, flux, notifications et catalogues mis en cache restent soumis au contexte. Le chargement direct de CSS/médias autorisés reste une question de transport distincte ; MCP n'impose pas de transporter une vidéo entière dans un résultat d'outil. NET-07 (candidat) : un outil MCP du site A ne devient pas accessible depuis B ; NET-08 (candidat) : version MCP incompatible refusée sans repli vers une API métier directe.

## Alternatives et compromis

Un bootstrap HTTP séparé et un SOM publié comme ressource MCP sont deux pistes. L'origine unique réduit les exceptions ; une délégation contrôlée facilite CDN et authentification mais élargit la surface de sécurité.
