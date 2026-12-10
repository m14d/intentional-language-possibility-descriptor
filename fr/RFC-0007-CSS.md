# RFC 0007 — CSS, cosmétique et disposition

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0007 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0005](RFC-0005-ELEMENTS.md), [RFC-0006](RFC-0006-COMPOSITION.md), [RFC-0010](RFC-0010-SECURITY.md), [RFC-0011](RFC-0011-CHROMIUM.md).
[English](../en/RFC-0007-CSS.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Réutiliser CSS facilite la stylisation tout en exigeant un profil précis pour les éléments sémantiques et les styles générés.

## 1. Décision fondatrice
ILPD conserve CSS. Les éléments normalisés, y compris formulaires et conteneurs, sont stylisables. Aucun langage cosmétique propriétaire n'est requis. Le site publie son style de référence ; l'agent peut adapter le style au contexte et aux préférences. La disposition est calculée par le moteur à partir du Composition Tree et du CSS.

## 2. Profil CSS initial proposé
| Domaine | Fonctionnalités candidates |
|---|---|
| Sélection | type, classe, identifiant, descendants, enfants, états :focus, :disabled, :invalid |
| Apparence | couleurs, arrière-plans, bordures, arrondis, ombres, opacité |
| Texte | police, taille, graisse, interligne, alignement, direction |
| Layout | box model, dimensions min/max, padding, margin, gap, Flexbox, Grid, positionnement |
| Adaptation | variables CSS, media queries, color scheme, zoom, préférences de mouvement |
| Médias | object-fit, aspect-ratio, dimensions, visibilité |

Ce profil ne garantit pas la prise en charge complète de CSS. Un manifeste de fonctionnalités testées sera établi. Les propriétés sans effet sur une primitive sont ignorées ou diagnostiquées selon une règle à spécifier.

## 3. Cascade proposée
Pour les déclarations ordinaires, priorité croissante : navigateur, site, agent, utilisateur. La cascade exacte (origines, spécificité, ordre, couches, `!important`) reste à normaliser en s'appuyant sur CSS existant. Les contraintes de sécurité et d'accessibilité critiques sont imposées hors de cette cascade. Le chrome du navigateur et les confirmations fiables ne sont pas stylisables par le site ou l'agent.

```css
:root { --accent: #2563eb; --radius: 8px; }
view.dashboard { display: grid; gap: 12px; grid-template-columns: repeat(2, 1fr); }
chart, map, image, video { border-radius: var(--radius); }
text { line-height: 1.5; }
input:invalid { border-color: #b91c1c; }
button:focus { outline: 2px solid var(--accent); }
@media (max-width: 700px) { view.dashboard { grid-template-columns: 1fr; } }
```

## 4. Sous-éléments normalisés
Les axes, séries et légendes des graphiques, marqueurs et routes des cartes, commandes des médias doivent être stylisables. Il faut définir une surface publique limitée : pseudo-éléments ou parties nommées internes (choix ouvert). `chart::axis` et `map::marker` sont des exemples d'extensions possibles, pas des sélecteurs CSS standard existants. Un style ne doit pas changer une donnée, son unité ou son sens.

## 5. Sécurité des styles
Le navigateur contrôle `url()`, `@import`, polices, images, masques et toutes les requêtes initiées par le CSS. Le profil initial bloque `@import` distant et toute URL hors contexte ou non déclarée. Un style ne peut contourner la validation d'un formulaire, masquer une confirmation native, simuler le chrome de sécurité ou exporter des données sensibles. Le CSS généré passe par un validateur avant application atomique.

## 6. Intégration de Blink
Deux pistes à expérimenter (RFC-0011) : des nœuds ILPD natifs adaptés au moteur de style et de layout, ou un arbre interne technique compatible Blink sans HTML fourni par les sites. La réutilisation de Blink n'est pas automatique : sélection, cascade, layout, peinture et accessibilité doivent être vérifiés. La sémantique publique ne dépend pas du choix interne.

## 7. Tests
CSS-01 : sélecteurs par type/classe/id sur toutes les primitives ; CSS-02 : disposition responsive Flexbox/Grid ; CSS-03 : cascade site/agent/utilisateur ; CSS-04 : changement de thème sans perte d'état ; CSS-05 : blocage d'URL externe et masquage de chrome ; CSS-06 : focus visible, contrastes et mouvement réduit selon les exigences retenues ; CSS-07 : style indépendant de deux instances Chart.

## 8. À décider
Profil précis et matrice des propriétés, cascade normative, parties stylisables, héritage, media queries, accessibilité et algorithme de résolution. Références de conception : spécifications CSS du W3C (Selectors, Cascade, Flexbox, Grid, Media Queries).

## 9. Ressources référencées par MCP

Le passage aux capacités métier MCP ne supprime pas le contrôle des chargements CSS. Une URI retournée par un serveur MCP n'est pas automatiquement autorisée dans `url()` ou `@import`. Le transport des styles/médias est distinct de la liaison des actions métier et reste à préciser dans le profil ILPD–MCP ; voir [RFC-0012](RFC-0012-MCP.md).

## Alternatives et compromis

Mapper les styles agent sur les origines ou couches CSS existantes limite les extensions ; ajouter une origine dédiée exige de spécifier ses interactions avec toute la cascade. Aucun choix n'est arrêté.
