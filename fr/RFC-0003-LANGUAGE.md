# RFC 0003 — Langage déclaratif ILPD

| Métadonnée | Valeur |
|---|---|
| Identifiant | RFC-0003 |
| Projet | ILPD — Intentional Language Possibility Descriptor |
| Statut | Brouillon — soumis à discussion |
| Langue | Français |

**Dépendances et renvois :** [RFC-0002](RFC-0002-SOM.md), [RFC-0004](RFC-0004-PROTOCOL.md).
[English](../en/RFC-0003-LANGUAGE.md) · [Index des RFC](README.md)

**Statut du texte :** proposition de spécification ouverte à discussion, sans statut officiel IETF ou W3C. Les mots MUST, MUST NOT, SHOULD, SHOULD NOT et MAY sont interprétés selon [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), uniquement en majuscules. Leur force ne change pas le statut candidat d'une proposition.

**Participation :** voir [CONTRIBUTING.md](CONTRIBUTING.md). Les exemples sont illustratifs tant qu'une grammaire ou un profil n'est pas stabilisé.

## Motivation

Une syntaxe déclarative analysable permet de valider les possibilités avant leur activation, avec des diagnostics reproductibles et sans code arbitraire.

## 1. Objet
ILPD décrit le SOM d'un site. Il n'est ni un document HTML, ni un langage de scripts arbitraires. Le site ne prescrit pas les vues finales. Les expressions calculées éventuelles sont limitées et typées ; leur exécution appartient au moteur, jamais à un interpréteur de code fourni par le site.

## 2. Front-end du langage
Le pipeline proposé est Lexer → Parser → AST → résolution des symboles et des types → validation sémantique → SOM immuable. Le parseur conserve les plages source pour chaque déclaration et retourne des diagnostics structurés. La validation réseau et les autorisations sont distinctes de la validation syntaxique.

## 3. Grammaire de travail (EBNF indicative)
```ebnf
Document    = "application", Identifier, "{", { Declaration }, "}" ;
Declaration = Entity | Resource | Possibility | Property ;
Entity      = "entity", Identifier, "{", { Field }, "}" ;
Resource    = "resource", Identifier, "{", { Property }, "}" ;
Possibility = "possibility", Identifier, "{", { Property | Block }, "}" ;
Block       = Identifier, "{", { Field | Property | Block }, "}" ;
Field       = Identifier, ":", Type, [ "{", { Property }, "}" ] ;
Property    = Identifier, ":", Value ;
Type        = Identifier, [ "<", Type, { ",", Type }, ">" ] ;
Value       = String | Number | Boolean | Identifier | List ;
List        = "[", [ Value, { ",", Value } ], "]" ;
```
Cette grammaire est illustrative : les alternatives Field/Property doivent être désambiguïsées dans la grammaire définitive par le contexte de déclaration, et les séparateurs, commentaires, échappements, littéraux et encodage seront précisés. Aucun parseur conforme n'est prétendu disponible.

## 4. Exemple de document
```rust
application RealEstate {
    stylesheet: "/site.css"
    mcp_server: "https://immo.example/mcp"
    entity Property {
        price: Money<EUR>
        surface: Area<M2>
        location: GeoPoint
        photos: Collection<Image>
    }
    resource properties {
        mcp_resource: "https://immo.example/data/properties"
        returns: Collection<Property>
    }
    possibility search {
        description: "Rechercher des biens"
        parameters {
            budget: Money<EUR> { min: 50000 required: true }
        }
        action {
            protocol: MCP
            tool: "search_properties"
            returns: Collection<Property>
        }
    }
}
```
Exemple de syntaxe envisagée, non validé par un parseur. La règle des propriétés typées (notamment `returns`) sera affinée lors de la formalisation de la grammaire. `mcp_server`, `mcp_resource`, `protocol` et `tool` sont des propositions de syntaxe, pas des champs MCP standards. La ressource est résolue via le client MCP, sous contrôle du contexte. Le contrat métier utilise MCP ; voir [RFC-0012](RFC-0012-MCP.md).

## 5. Exigences de conception
- Les déclarations sont déterministes, bornées et indépendantes de la langue naturelle des descriptions.
- Les types sont résolus avant activation du document. Aucune conversion implicite ambiguë de devise ou d'unité.
- Les chemins sont résolus par le contexte réseau, non par le parseur. Les imports distants ne sont pas autorisés dans le profil initial proposé.
- Les champs obligatoires inconnus et versions majeures non supportées bloquent l'activation. Le traitement des extensions optionnelles est à normaliser.
- Une erreur indique code, message, emplacement et déclaration concernée, sans exposer de secrets.

## 6. Conformité
LANG-01 : parser un document minimal et produire un AST ; LANG-02 : rejeter une accolade manquante avec position ; LANG-03 : rejeter un type ou symbole non résolu ; LANG-04 : vérifier que les données ne permettent aucune exécution arbitraire ; LANG-05 : tests de limites de taille, profondeur et entrées malformées.

## 7. À décider
Grammaire non ambiguë, représentation des expressions, modules locaux, format canonique, politique d'extensions, encodage UTF-8 proposé, versionnement, outil de formatage et diagnostics. Un corpus de fixtures positives et négatives accompagnera la grammaire stabilisée.

## Alternatives et compromis

Une syntaxe dédiée favorise la lisibilité métier ; une représentation structurée existante peut simplifier les outils. Le format canonique et les éventuelles représentations équivalentes restent à comparer.
