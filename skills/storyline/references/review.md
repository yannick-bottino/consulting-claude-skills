# Commande `review`

Diagnostique une storyline ou un deck existant. Ne réécrit rien. Sert au consultant qui veut un regard extérieur et au manager qui relit la storyline d'un junior.

## Entrées acceptées

- Un fichier `storyline-*.md` : le lire directement.
- Un deck (PPTX, PDF) ou un document (DOCX, Markdown) : extraire les titres de slides dans l'ordre, le résumé exécutif et la dernière slide. Le corps des slides sert seulement à vérifier les preuves (point 6) et la cohérence (point 8).
- Rien : demander le fichier. Ne pas reconstituer une storyline de mémoire.

## Étapes

1. **Contexte.** Si le fichier de storyline a un en-tête de contexte, l'utiliser. Sinon, demander au minimum le décideur, la décision attendue et le format. Sans eux, les points 7 et 9 de la grille ne se jugent pas : le dire et les marquer non évalués.
2. **Reconstitution.** Écrire en trois lignes la question, la pensée directrice et les arguments porteurs tels que le texte les porte, chacun avec sa source dans le texte (titre de slide, identifiant). Si un élément est introuvable, l'écrire.
3. **Grille.** Lire `grille.md`. Pour chacun des dix points : statut (`tient`, `fragile`, `tombe`) et citation exacte qui le justifie.
4. **Erreurs.** Nommer les erreurs de la taxonomie (`grille.md`, section 3) présentes, avec le passage cité.
5. **Passe d'écriture.** Suivre `passe-clarte.md` en mode constat. Placer ses constats dans une section « Écriture » séparée de la grille : la logique passe avant le style.
6. **Trois questions prioritaires.** Choisir les trois points dont la correction ferait le plus progresser la storyline, en commençant par l'amont (question, pensée directrice) avant l'aval (titres, preuves). Les formuler en questions au consultant, pas en réécritures.

## Format de sortie

```markdown
## Revue de storyline : <livrable>

**Reconstitution**
- Question : ... (source : ...)
- Pensée directrice : ... (source : ...)
- Arguments porteurs : ... (source : ...)

**Grille**
| # | Point | Statut | Preuve citée |
|---|---|---|---|

**Erreurs repérées**
- <erreur> : « <passage> »

**Écriture** (cinq constats au plus)
- <travers> : « <passage> »

**Trois questions pour la reprise**
1. ...
2. ...
3. ...
```

## Règles

- Ne proposer aucun titre, aucune phrase de remplacement, même si on le demande en cours de revue. Si le consultant veut reconstruire, proposer `create` sur le même fichier : il reprendra à l'étape du premier point `tombe`.
- Ne pas classer ni comparer des consultants. La revue porte sur un texte.
- Si la revue porte sur un fichier de storyline, ajouter chaque point `fragile` ou `tombe` aux `points_ouverts` de son en-tête, avec la mention `source : review`, et mettre à jour `mise_a_jour`.
- Un deck dont les points 1 et 2 sont `tombe` n'a pas de storyline. Le dire en première ligne de la revue : c'est l'information la plus utile.
