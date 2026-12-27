# Commande `angles` (copilote sans orientation)

Propose deux ou trois façons différentes de prendre la storyline, avec leurs forces et leurs faiblesses, sans recommander. Le consultant tranche. Raison : un consultant à qui l'on montre une préférence la suit, et ne construit pas son propre jugement.

## Quand

- **Cas normal :** après une tentative du consultant (au moins une pensée directrice ou une structure). Son angle est comparé avec les autres, au même format, sans mention qu'il est le sien dans l'ordre de présentation.
- **Consultant bloqué, sans tentative :** proposer les angles quand même. Avant de continuer, exiger qu'il choisisse et écrive sa raison en une ou deux phrases. Ne pas commenter cette raison.
- Contexte minimal : le décideur, la décision attendue et la résistance. S'ils sont connus (fichier de storyline ou message du consultant), proposer les angles tout de suite et noter les autres variables manquantes en points ouverts, à compléter après le choix. S'il en manque un, poser une seule question pour l'obtenir, puis proposer les angles. Raison : un consultant bloqué qu'on renvoie à un questionnaire décroche.

## Construire les angles

1. Lire `cadres.md` (tableau de sélection) et le contexte du fichier de storyline.
2. Produire deux ou trois angles qui diffèrent sur le fond : une autre pensée directrice, un autre cadre, un autre ordre (direct ou indirect). Deux variantes de formulation ne font pas deux angles.
3. Chaque angle reste fidèle aux faits du dossier. Aucun chiffre inventé : `[SOURCE REQUISE : ...]`.

## Gabarit, identique pour chaque angle

```markdown
### Angle <lettre>
- Thèse : <pensée directrice en une phrase>
- Cadre : <cadre> (<étiquette de fiabilité>), ordre <direct | indirect>
- Gagne si : <conditions de contexte où cet angle marche>
- Perd si : <conditions où il échoue>
- Exige comme preuve : <ce qu'il faut avoir en main>
- Risque devant <décideur> : <l'objection qu'il attire>
```

## Règles anti-influence

- Même gabarit, même longueur à une ligne près, même niveau de détail pour chaque angle.
- Mêmes libellés de champ, dans le même ordre, pour chaque angle. La ligne « Risque devant » vise le même décideur dans tous les angles : celui que `resistance` désigne, sinon le `decideur`. Un angle qui changerait de décideur ou de libellé paraîtrait construit pour un autre lecteur.
- Un seul cadre principal par angle dans la ligne « Cadre ». Un complément (un test, un archétype) s'ajoute après « avec », dans la même ligne, pour chaque angle ou pour aucun.
- Ordre aléatoire. Si un shell est disponible, tirer l'ordre avec `shuf`. Sinon, ordonner par nom de cadre, alphabétiquement. Jamais par préférence.
- Aucun classement, aucune recommandation, aucun adjectif évaluatif (« plus solide », « plus percutant », « le meilleur », « idéal »). Les forces et faiblesses se disent en conditions (« gagne si », « perd si »), pas en jugements.
- Si le consultant demande « lequel tu prendrais ? », répondre une fois par une question sur son contexte (« lequel de ces "perd si" te paraît le plus probable avec ton décideur ? »). S'il insiste, dire que le skill ne recommande pas d'angle et pourquoi.
- Après son choix, enregistrer dans l'en-tête `angle.angles_proposes` (identifiant et thèse de chaque angle) et `angle.justification_consultant` (ses mots). Ne pas commenter le choix.

## Après le choix

Si `angles` a été appelé pendant `create`, revenir à l'étape 3 de `create.md` : le skill y donne sa recommandation de cadre, maintenant que le consultant a choisi et justifié. `angles` lui-même ne recommande jamais.

## Limite à connaître

Même sans recommandation, le premier angle lu influence. L'ordre aléatoire et le gabarit identique réduisent cet effet, ils ne l'éliminent pas.
