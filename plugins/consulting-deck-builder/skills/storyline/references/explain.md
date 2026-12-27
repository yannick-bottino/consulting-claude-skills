# Commande `explain` et question « pourquoi ? »

Explique au consultant les cadres d'une storyline : où chacun intervient, pourquoi il s'applique, ce qu'il met en avant, ce qu'une alternative aurait changé, et le compromis accepté. Sert à comprendre une storyline faite, la sienne ou celle d'un autre, et à explorer d'autres idées.

## Sommaire
1. Règle de moment
2. Commande `explain`
3. « Pourquoi ? » pendant `create`
4. Format compact et format détaillé

## 1. Règle de moment

Une explication complète, alternatives et compromis compris, ne vient qu'après le choix du consultant. Avant son choix, les alternatives passent par le gabarit neutre d'`angles.md` : même structure pour chacune, ordre aléatoire, aucun classement, aucun adjectif évaluatif. Raison : un consultant qui lit les compromis avant de choisir s'ancre sur ce que le skill met en avant.

Un choix compte comme fait quand il est écrit dans le fichier de storyline : `angle.cadre` et `angle.justification_consultant` pour l'étape 3, la ligne de l'étape dans `# Cadres mobilisés` pour les autres étapes.

## 2. Commande `explain`

1. Lire `storyline-<livrable>.md` dans le dossier de mission. S'il n'existe pas, lire le deck ou la storyline que le consultant désigne, puis reconstituer les cadres comme `review` (étape « Reconstitution » de `review.md`). Dire que la reconstitution est une lecture du skill, pas l'intention de l'auteur.
2. Pour chaque cadre ou test listé dans `# Cadres mobilisés`, ou reconstitué, produire le format détaillé de la section 4. Ordre : celui des étapes.
3. Sources : `cadres.md`. « Met en avant » vient des lignes « Mécanique » et « Choisir ». « Compromis » vient de la ligne « Éviter » et du « Signal d'échec ». Les alternatives viennent des lignes voisines de la table de sélection, pour le même objectif ou la même audience.
4. Citer pour chaque « pourquoi ici » la variable de contexte du fichier (`contexte.*`) et son statut. Une variable `supposee` se dit supposée. Une variable absente donne « non justifié par le contexte : <variable> manque », jamais une raison inventée.
5. Laisser le fichier de storyline tel quel : `explain` lit, il n'écrit pas. Le fichier appartient à son auteur, qui n'est pas toujours le consultant. Si des cellules « Met en avant » ou « Alternative et compromis » sont vides, le dire en une ligne au début de la réponse, avec la proposition de les remplir (marque `[rédigé par le skill]`) sur accord. Jamais en fin de réponse : la fin appartient à la question.
6. Terminer la réponse par une seule question ouverte, par exemple « Lequel de ces compromis te gêne devant ce décideur, et pourquoi ? ». Elle est la dernière phrase, seule dans son paragraphe : ni offre, ni proposition, ni seconde question dans les lignes qui la précèdent ou la suivent. Pas de question fermée à deux options (« A ou B ? ») : le consultant doit pouvoir répondre avec ses mots. Une seule interrogation : pas deux questions jointes par « et » ou par une virgule. « …, et pourquoi ? » reste permis, car il prolonge la même question.

Argument facultatif : `explain <étape | cadre>` limite l'explication à une étape ou à un cadre.

Si une étape n'est pas encore tranchée dans le fichier, la règle de moment s'applique : pour cette étape, présenter les options au gabarit d'`angles.md`, sans compromis comparés.


## 3. « Pourquoi ? » pendant `create`

À toute étape, le consultant peut demander « pourquoi ? », « pourquoi ce cadre ? », « et si on faisait autrement ? » ou « explique ».

- Étape déjà tranchée par le consultant : répondre au format détaillé pour le cadre de l'étape, puis reprendre le parcours où il était.
- Étape pas encore tranchée : présenter deux à quatre options au gabarit d'`angles.md`, sans recommandation ni compromis comparés, et rappeler que la recommandation viendra après son choix. Le consultant demande parfois pourquoi un cadre précis (« pourquoi une pyramide ? ») : ce cadre devient l'un des angles, au même gabarit et à la même longueur que les autres. Chaque cadre apparaît une seule fois ; une variante d'ordre direct ou indirect tient dans sa ligne « Cadre ». Raison : une section qui défend le cadre cité avant les autres ancre le consultant sur lui.
- Pour un test que le skill applique à l'étape (ABT, MECE, lecture des titres), dire ce qu'il vérifie et pourquoi il s'applique au contexte. Un test n'est pas un choix du consultant : la règle de moment ne le concerne pas.
- Une seule explication par demande. Ne pas enchaîner sur un cours.

## 4. Format compact et format détaillé

Format compact : une ligne par cadre, dans `# Cadres mobilisés` et à l'étape 7 de `create`.

| Étape | Cadre ou test | Pourquoi ici | Met en avant | Alternative et compromis | Fiabilité |
|---|---|---|---|---|---|

Format détaillé, par cadre :

```
<Cadre> (<étiquette de fiabilité>), étape <n>
Où : <partie de la storyline concernée, identifiants cités>
Pourquoi ici : <variable de contexte citée, avec son statut>
Met en avant : <ce que le décideur voit en premier grâce à ce cadre>
Alternatives : <cadre A> aurait mis en avant <...> ; <cadre B> aurait mis en avant <...>
Compromis accepté : <ce que le cadre retenu sacrifie pour ce décideur>
Signal d'échec à surveiller : <ligne « Signal d'échec » de cadres.md>
```

Deux alternatives au plus par cadre, au total : une variante d'ordre (direct ou indirect) compte comme une alternative. Les autres pistes restent hors de la réponse. Ne jamais attribuer une alternative à un cabinet nommé (règles de `cadres.md`).
