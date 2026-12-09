# Commande `create` (modes coach et express)

Parcours en huit étapes, de 0 à 7. Chaque étape écrit dans le fichier de storyline (`gabarit-storyline.md`) et note l'étape atteinte dans l'en-tête.

## Sommaire
1. Modes
2. Conduite du coaching
3. Étapes 0 à 7
4. Points ouverts

## 1. Modes

| | Coach (par défaut) | Express |
|---|---|---|
| Qui écrit | le consultant | le skill, à partir du dossier de mission |
| Étapes bloquantes | 1 et 2 | 2 seulement |
| Tests | appliqués, le consultant corrige | appliqués, chaque échec devient un point ouvert |
| Marque | sur les rares textes du skill | sur tout texte du skill |

En express, l'étape 2 reste bloquante : le skill exige la phrase de réponse du consultant avant de rédiger quoi que ce soit au-delà du contexte et de la question. Raison : la pensée directrice est la seule chose qu'un consultant doit pouvoir défendre seul devant le client.

## 2. Conduite du coaching

- Une question à la fois. Attendre la réponse.
- Quand un test échoue, citer les mots exacts du consultant, nommer le test, puis poser une question qui pointe le manque. Ne pas reformuler à sa place.
  - Exemple : « Ta réponse est "la data chez Velora". C'est un sujet, pas une affirmation. Qu'est-ce que le DG devrait croire sur la data après ta présentation ? »
- Adapter l'aide au niveau observé :
  - Le consultant passe les tests du premier coup : passer en questions socratiques courtes (« so what ? », « pourquoi ? », « comment le sais-tu ? »).
  - Deux échecs de suite sur le même test : donner un gabarit à trous (par exemple « [décideur] doit [décision] parce que [raison 1], [raison 2], [raison 3] »), puis un exemple travaillé sur une mission fictive différente. Jamais sur sa mission.
  - Le consultant se dit bloqué : proposer la commande `angles` (règles dans `angles.md`).
- Ne jamais valider une étape par politesse. Une étape passe quand son test passe, ou, pour une étape indicative, quand le consultant choisit de continuer avec un point ouvert.

## 3. Étapes

### Étape 0 : contexte
Suivre `contexte.md`. Créer le fichier de storyline avec l'en-tête. Indicative en coach comme en express, mais toute variable vide devient un point ouvert.

### Étape 1 : question directrice (bloquante en coach)
Le consultant écrit une question, pas un sujet.
Test : la question nomme le décideur ou son périmètre, appelle une réponse qu'on peut trancher, porte une échéance ou une contrainte. « La stratégie data » échoue. « Quels trois cas d'usage data Velora doit-elle financer en 2027, à budget constant ? » passe.

### Étape 2 : pensée directrice (bloquante dans les deux modes)
Le consultant écrit la réponse en une phrase, dans `# Réponse`.
Tests :
- C'est une affirmation qu'on peut contester. Un sujet, un constat neutre ou une promesse de méthode (« nous allons analyser ») échoue.
- Elle répond à la question de l'étape 1, et à elle seule.
- Test ABT : la phrase se reformule en « [situation] ET [fait], MAIS [tension], DONC [réponse] ». Si le « mais » ou le « donc » manque, il n'y a pas de tension, donc pas de raison d'écouter.
- En début de mission, la réponse est une hypothèse. L'écrire quand même et la marquer `{preuve : hypothese}`. Ne pas en avoir est un échec. Se tromper ne l'est pas.

### Étape 3 : angle et cadre
Le consultant choisit le cadre et l'ordre. Lire `cadres.md` (tableau de sélection, section « Ordre direct ou indirect ») et `patterns-livrables.md` pour le type de livrable.
Test : le cadre colle à l'objectif (informer, convaincre, décider, aligner, alerter) et à la résistance notés à l'étape 0. Si le consultant choisit un cadre qui ne colle pas, citer l'écart et demander pourquoi. Il peut avoir une raison valable. Noter sa justification dans `angle.justification_consultant`.
S'il hésite entre plusieurs approches ou se dit bloqué : passer par `angles.md`.

### Étape 4 : pyramide
Le consultant écrit 3 à 5 arguments porteurs (`## [An]`) et l'ouverture.
Tests :
- Chaque argument est une affirmation, pas une rubrique.
- Les arguments sont de même nature et ne se recouvrent pas (MECE). Pas de case « autres ».
- Lus ensemble, ils suffisent à prouver la pensée directrice. Demander : « si les trois sont vrais, le DG est-il obligé de conclure comme toi ? »
- Groupement déductif (chaîne de raisonnement) ou inductif (raisons parallèles) : le nommer. Une chaîne déductive longue casse si un seul maillon est contesté. Le signaler si la résistance est forte.
- L'ouverture contient une complication. Sans complication, pas de tension.

### Étape 5 : ghost deck
Le consultant écrit, sous chaque argument porteur, les slides (`### [An.m]`) en titres d'action, et sous chaque slide les preuves attendues avec leur statut.
Tests :
- Lecture des titres seuls, dans l'ordre : ils racontent toute l'histoire. Faire l'exercice à voix haute : lister les titres et demander au consultant ce qui manque.
- Chaque titre est une phrase complète qui dit une conclusion. Un titre de sujet (« Analyse des coûts ») échoue.
- Un message par slide.
- Chaque titre se résume dans l'argument porteur au-dessus de lui.
- Chaque preuve dit ce qui doit être vrai et la donnée qui le prouvera. Compter les preuves `hypothese` et `a_rechercher` : c'est le plan de travail restant, le dire.

### Étape 6 : robustesse
Lire `grille.md`, section « Tests de robustesse ». Le consultant répond, le skill ne répond pas à sa place.
- Toulmin sur chaque argument porteur : quelle donnée, quelle garantie relie la donnée à l'affirmation, quelle réserve, quelle réfutation possible.
- Contre-argument le plus fort du décideur ou de l'opposant noté à l'étape 0. Le consultant écrit sa réponse dans `# Robustesse`.
- Pré-mortem : « Nous sommes après le comité, la recommandation a été rejetée. Pourquoi ? » Le consultant liste les causes. Chaque cause non traitée devient un point ouvert.
- Puis passer la grille complète de `grille.md` sur le fichier, comme le ferait `review`, et noter chaque point « fragile » ou « tombe » en point ouvert.

### Étape 7 : clôture
- Relire les points ouverts avec le consultant. Pour chacun : traité, accepté (avec raison), ou reporté.
- Rappeler les preuves encore `hypothese` ou `a_rechercher`.
- Proposer la suite, sans la lancer : `export` vers un générateur de slides, revue par un manager avec `review`, construction du deck avec un skill de fabrication de slides.

## 4. Points ouverts

Tout test indicatif qui échoue, et que le consultant choisit de ne pas corriger, devient une ligne dans `points_ouverts` : identifiant, étape, test, constat cité, statut `ouvert`. Ne jamais supprimer un point ouvert : le passer à `traite` ou `accepte` avec la raison. Le manager qui relit doit voir l'état réel de la storyline.
