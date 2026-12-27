# Passe de clarté (dé-slop de l'écriture)

Lue à l'étape 7 de `create`, en fin de `create express` et à l'étape 5 de `review`. Elle traite l'écriture de la storyline, pas sa logique : la logique a déjà été testée.

## Ce qui passe, ce qui ne passe pas

- Passe : la question directrice, la pensée directrice, l'ouverture, les arguments porteurs, les titres d'action, le texte des preuves.
- Ne passe pas : l'en-tête YAML, les identifiants, les statuts de preuve, le drapeau `eliminatoire`, les verdicts, les balises `{elague : ...}`, les sections `# Cadres mobilisés` et `# Historique`.

## Quel outil

1. Si le skill `clarity` est disponible (son nom dépend de l'installation, par exemple `anthropic-skills:clarity`), l'invoquer avec le texte extrait. Il charge lui-même ses règles pour le français.
2. Sinon, si `deslop` est disponible (même plugin que ce skill), l'invoquer en mode `text`, en détection seule.
3. Sinon, dire en une phrase qu'aucun outil de clarté n'est installé, et passer.

## Quel mode

| Commande | Mode de l'outil | Qui corrige |
|---|---|---|
| `create` (coach) | `review` de `clarity`, ou détection de `deslop` | le consultant |
| `review` | `review` de `clarity`, ou détection de `deslop` | personne : c'est un constat |
| `create express` | `rewrite` de `clarity`, seulement sur les lignes marquées `[rédigé par le skill]` | le skill |

En coach et en `review`, ne rien réécrire, même si l'outil propose des reformulations. Rendre au plus cinq constats, chacun avec le passage cité et le travers nommé. Le consultant corrige lui-même. En express, les lignes écrites par le consultant ne sont jamais réécrites.

## Garde-fous propres à une storyline

- Un titre d'action reste une phrase complète qui dit une conclusion. Rejeter toute correction qui le ramène à un titre de sujet ou qui retire son « so what ».
- Aucun fait, chiffre, source, identifiant ou condition ne change. Rejeter toute correction qui en déplace un.
- La marque `[rédigé par le skill]` reste sur une ligne réécrite.
- Une correction de style qui affaiblit la pensée directrice (ajout de prudence, de nuance vague) se rejette : la pensée directrice doit rester contestable.
