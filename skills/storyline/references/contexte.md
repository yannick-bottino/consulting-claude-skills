# Contexte de mission : les six variables

Lu à l'étape 0 de `create` et au début de `review`. Le contexte choisit le cadre, pas l'inverse : ne proposer aucun cadre avant d'avoir les six variables.

## Les six variables

| Variable | Question à résoudre | Pourquoi elle compte |
|---|---|---|
| `decideur` | Qui tranche, nommément ou par fonction ? | Une storyline s'écrit pour une personne, pas pour « le client ». |
| `decision_attendue` | Que doit-il décider, valider ou faire à la fin ? | Fixe la question directrice et la dernière slide. Pas de décision : c'est une note d'information, le dire. |
| `croyance_actuelle` | Que pense-t-il aujourd'hui du sujet ? | Point de départ du From-To. Sans lui, on ne sait pas quoi démontrer. |
| `resistance` | Qui résistera, sur quoi, avec quel poids ? | Pèse sur l'ordre (direct ou indirect) et sur la robustesse exigée. |
| `format` | Deck lu, deck présenté, mémo ? Durée ? | Deck lu : titres porteurs et denses. Présenté : un message visuel par slide. Mémo : prose, résumé en tête. |
| `moment_livrable` | Où en est la mission, quel type de livrable ? | Début : hypothèses. Milieu : confirmé ou infirmé. Fin : recommandation. Le type renvoie à `patterns-livrables.md`. |

## Procédure

1. Chercher la matière dans le dossier de mission accessible : brief, proposition commerciale, comptes rendus, transcripts, notes, livrables précédents. Lire seulement ce qui renseigne les six variables.
   En lisant, relever les termes que le client emploie pour les objets de la mission (projets, scénarios, entités, indicateurs). Les inscrire dans `# Lexique` du fichier de storyline, avec leur source. Raison : les mots du client se lisent plus vite que ceux du cabinet.
2. Remplir les six variables dans l'en-tête du fichier de storyline. Pour chacune, noter le statut et la source :
   - `extraite` : écrite telle quelle dans un document. Citer le document.
   - `supposee` : déduite par le skill. Dire de quoi.
   - `confirmee` : validée par le consultant.
3. Présenter le tableau rempli au consultant. Poser une question par variable `supposee` ou vide, une à la fois. Ne pas confirmer à sa place.
4. En mode coach, l'étape 0 se termine quand les six variables sont `confirmee` ou explicitement laissées vides par le consultant (noter alors un point ouvert).

## Signaux d'alerte à dire au consultant

- `decideur` vaut « le COMEX » ou « le client » : demander qui, dans ce groupe, fait basculer la décision.
- `decision_attendue` est un verbe d'information (« présenter », « faire le point ») : demander ce que le décideur doit faire différemment après la réunion.
- `croyance_actuelle` ou `resistance` est vide ou `supposee` : c'est un trou de mission avant d'être un trou de storyline. Proposer un questionnaire sponsor (section suivante) et poser, dans la même réponse, la première question sur l'envoi. Le point ouvert reste `ouvert` jusqu'à la réponse.
- `resistance` forte et `format` présenté sans pré-alignement : signaler le risque de surprise en réunion. Le préalignement individuel avant un comité est une pratique courante, non sourcée.

## Questionnaire sponsor

Proposé quand `croyance_actuelle` ou `resistance` est vide ou `supposee`. Le consultant décide de l'envoyer ; le skill ne l'envoie jamais.

1. Interroger le consultant sur l'envoi, pas sur le sujet : à qui il l'adresse (sponsor, chef de projet client, manager) et ce qu'il doit obtenir en retour. Une question à la fois. Raison : le consultant peut toujours répondre sur l'envoi, alors qu'il ignore justement ce que pense le décideur.
2. Écrire `questionnaire-sponsor-<livrable>.md` dans le dossier de mission, marqué `[rédigé par le skill]` en tête :
   - une phrase d'objet : quel livrable, quelle décision, pour quand ;
   - trois à cinq questions, de la plus importante à la moins importante ;
   - chaque question vise l'écart entre ce que sait le destinataire et ce qui manque à la storyline : ce que le décideur croit aujourd'hui, ce qui le ferait changer d'avis, qui résistera et sur quoi, ce qu'il a déjà rejeté.
3. Questions ouvertes, courtes, une idée chacune, dans le registre du destinataire. Aucune hypothèse du cabinet glissée dans la question.
4. Noter le chemin du questionnaire dans le point ouvert. À la réponse, mettre à jour la variable (`confirmee`, source : questionnaire) et passer le point à `traite`.

