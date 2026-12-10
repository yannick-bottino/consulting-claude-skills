# Grille de revue, taxonomie des erreurs, tests de robustesse

Lu par `review` et par l'étape 6 de `create`. La grille est une conception propre à ce skill, construite à partir de pratiques courantes du conseil. Aucune grille publique de cabinet n'a été trouvée. Ne pas la présenter comme la grille d'un cabinet.

## Sommaire
1. Statuts
2. Grille en dix points
3. Taxonomie des erreurs
4. Tests de robustesse

## 1. Statuts

| Statut | Sens |
|---|---|
| `tient` | le point résiste au challenge d'un client exigeant |
| `fragile` | le point existe, mais un client le ferait vaciller |
| `tombe` | le point manque ou se contredit |

Chaque statut cite entre guillemets le passage exact (titre, phrase, identifiant) qui le justifie. Un statut sans citation n'est pas rendu. Quand l'élément attendu manque, citer le passage qui occupe sa place (le titre ou le corps de slide le plus proche), jamais une paraphrase comme « aucun ». Pas de note chiffrée, pas de total : la grille n'est pas calibrée et un chiffre donnerait une fausse précision.

## 2. Grille en dix points

| # | Point | Ce qu'on vérifie | Tombe typiquement quand |
|---|---|---|---|
| 1 | Question directrice | Une question tranchable, pour un décideur, avec une échéance ou une contrainte ; des critères de succès et un hors-périmètre posés | c'est un sujet (« la stratégie data ») ; `fragile` si aucun critère de succès ni hors-périmètre n'est posé |
| 2 | Pensée directrice | Une phrase, une affirmation contestable, qui répond à la question | c'est un constat neutre ou une promesse de méthode |
| 3 | Lecture des titres | Les titres seuls, dans l'ordre, racontent toute l'histoire | il faut lire le corps des slides pour comprendre, ou un titre s'appuie sur une notion, un sigle ou un nom (« scénario B ») qu'aucun titre précédent n'a posé |
| 4 | Titres d'action | Chaque titre est une phrase qui dit une conclusion (« so what »), un seul message, une forme qui varie d'un titre à l'autre | titres de sujet (« Benchmark », « Contexte ») ; titre qui relit les chiffres du graphique sans dire ce qu'ils changent ; deux constats joints par « et » ; mot de comptage (« trois leviers ») qui ne correspond pas au contenu ; le même moule (« X, donc Y ») sur trois titres de suite |
| 5 | Arguments porteurs | 3 à 5, de même nature, sans recouvrement, suffisants ensemble | liste hétérogène, case « autres », un argument qui en contient deux |
| 6 | Preuves | Chaque affirmation a une preuve identifiée, ou est marquée hypothèse, et n'affirme pas plus que sa preuve | chiffres sans source, affirmations nues ; titre ou pensée directrice qui dépasse ce que la preuve établit ; un titre maintient une hypothèse que les données ont infirmée |
| 7 | Décision demandée | La fin dit au décideur ce qu'il doit décider ou faire ; si la décision engage des ressources, les jalons qui la feraient revoir (métrique, seuil, date, action) | « prochaines étapes » génériques, aucune décision ; jalons absents ou rangés en annexe |
| 8 | Cohérence | Le résumé exécutif dit la même chose que le corps, dans le même ordre ; dans un livrable long, un item par section et une slide de tête par section | le résumé est un sommaire, ou contredit une slide ; le résumé liste des slides ; une section commence sans dire sa réponse |
| 9 | Audience | Ordre, densité et vocabulaire collent au décideur, à sa résistance, au format | deck lu construit comme un deck présenté, jargon pour un COMEX, deux mots pour la même chose, termes du cabinet à la place de ceux du client |
| 10 | Contre-argument | L'objection la plus forte et l'alternative la plus forte sont identifiées et traitées | aucune objection anticipée ; aucune option plus petite, progressive ou pilote comparée à la recommandation |

« Non évalué » ne s'emploie que pour les points 7 et 9, et seulement quand le décideur, la décision attendue ou le format manquent. Pour les huit autres points, un élément absent est `tombe` : pas de résumé exécutif fait tomber le point 8.

Sur un deck existant, reconstituer d'abord la question, la pensée directrice et les arguments porteurs à partir du texte, en citant d'où on les tire. Si on ne peut pas les reconstituer, les points 1 et 2 sont `tombe`. C'est le diagnostic principal.

## 3. Taxonomie des erreurs

Taxonomie de travail issue de la pratique courante, non sourcée comme telle. Nommer l'erreur au consultant, avec le passage cité.

| Erreur | Signal dans le texte | Question à poser |
|---|---|---|
| Liste de constats | les titres décrivent ce qu'on a trouvé, sans conséquence | « Et donc, que doit faire le décideur de ce constat ? » |
| Récit chronologique | « nous avons d'abord », « puis », ordre des ateliers | « Si le DG ne lit qu'une slide, laquelle, et que dit-elle ? » |
| Titres de sujet | titres en groupe nominal | « Quelle phrase résume ce que cette slide prouve ? » |
| Titre-relevé | le titre recopie les valeurs du graphique ; sans ses chiffres, il ne dit plus rien | « Qu'est-ce que ce chiffre change pour la décision ? » |
| Titres en moule | trois titres de suite ou plus bâtis sur la même forme (« X, donc Y ») | « Quel lien unit ce titre au précédent : conséquence, opposition, précision ? » |
| Affirmation surdimensionnée | le titre dit « atteint l'objectif » alors que le chiffrage n'y arrive qu'en omettant un coût connu | « Ta preuve dit-elle exactement cela, coûts compris ? » |
| Réponse enterrée | la recommandation arrive après la moitié du deck | « Pourquoi le décideur doit-il attendre la slide 14 ? » |
| Déversement de données | plusieurs graphiques sans message, chiffres sans lecture | « Quel chiffre de cette slide change la décision ? » |
| Mélange de niveaux | un argument porteur et un détail au même niveau | « Lequel des deux résume l'autre ? » |
| Mauvaise question | la storyline répond à une question que le décideur ne se pose pas | « Le décideur a-t-il demandé ça ? » |
| Pas d'audience | aucun choix d'ordre ou de densité justifiable | « Pour qui est cette slide ? » |
| Storyline figée | des preuves contredisent la pensée directrice, elle n'a pas bougé ; un argument `revise` ou `refute` garde son titre | « Ce résultat change-t-il ta réponse ? » |
| Alternative de paille | la seule option écartée est celle que personne ne proposerait | « Quelle option un sceptique mettrait-il sur la table ? » |

## 4. Tests de robustesse

- **Toulmin** (Toulmin, *The Uses of Argument*, 1958) [DOC] : pour un argument porteur, identifier l'affirmation, la donnée, la garantie (pourquoi la donnée prouve l'affirmation), le fondement de la garantie, la réserve (« sauf si », « dans la plupart des cas ») et la réfutation possible. Une garantie implicite et contestable est le point faible le plus courant.
- **Contre-argument le plus fort** [PRATIQUE COURANTE] : formuler l'objection que le décideur ou l'opposant le plus influent poserait. Vérifier qu'une slide ou une phrase y répond.
- **Pré-mortem** (Klein, *Harvard Business Review*, 2007) [DOC] : supposer que la recommandation a été rejetée, lister pourquoi. Chaque cause plausible non traitée est un risque de storyline.
- **Audit de décision** [PRATIQUE COURANTE] (`cadres.md`) : pour une décision qui engage des ressources, attaquer la recommandation sur quatre points. (1) L'alternative la plus forte, souvent une version plus petite, progressive ou pilote, testée avec les mêmes chiffres. (2) Les coûts et contraintes déjà connus, réintégrés dans le chiffre clé. (3) Le seuil de bascule : la valeur de l'hypothèse la plus sensible à laquelle la recommandation cesse d'être juste. (4) Le calibrage : aucun titre n'affirme plus que ses preuves. Le seuil donne ensuite deux à cinq jalons de décision (métrique, seuil, date, action). Chaque constat va au corps s'il change ou conditionne la décision, en annexe s'il ne change pas la réponse, ou est écarté avec sa raison.
- **Verdict des hypothèses** [SECONDAIRE] (`cadres.md`) : en milieu et fin de mission, chaque argument porteur dont les preuves sont en main porte un verdict `confirme`, `revise` ou `refute`. Aucun titre ne maintient une hypothèse `revise` ou `refute`.
- **Test de l'ascenseur** [PRATIQUE COURANTE] : le consultant énonce la storyline en 30 secondes, sans support. S'il n'y arrive pas, la pensée directrice ou les arguments porteurs ne sont pas clairs pour lui.
