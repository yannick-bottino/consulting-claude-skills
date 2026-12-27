---
name: storyline
description: Coaches a consultant to build a storyline that holds before any slide is produced, reviews an existing storyline or deck, proposes alternative angles without steering, explains which frameworks a storyline uses, why, what they bring out and what the alternatives would trade off, and exports the result for a slide generator. Use whenever the user wants to structure a deliverable, find the storyline, the "fil rouge", the key message or the exec summary of a deck, a COPIL, a steering committee, a board memo, a recommendation, a diagnostic or a proposal, even if they never say "storyline". Triggers include "storyline", "storyliner", "construis la storyline", "aide-moi à structurer mon COPIL", "quel fil rouge pour ce livrable", "ghost deck", "pyramide de Minto", "SCQA", "relis la storyline de", "est-ce que ma storyline tient", "structure my deck", "review this storyline", "what's the so-what", "pourquoi ce cadre", "explique-moi cette storyline", "quelles alternatives". Commands: create, create express, review, angles, explain, export. Does not build slides: hand off to a deck-building skill for that.
argument-hint: "[create | create express | review <fichier> | angles | explain [étape | cadre] | export]"
---

# Storyline

Fait construire au consultant une storyline qui tient, avant toute slide. Le skill questionne, diagnostique et propose. Il montre à chaque étape les cadres qu'il applique et pourquoi, et donne sa recommandation de cadre une fois que le consultant a choisi et justifié le sien. Il n'écrit pas la storyline à la place du consultant, sauf en `create express`, et il marque alors ce qu'il a écrit.

## Règles communes à toutes les commandes

- Le consultant produit d'abord, le skill critique ensuite par des questions, puis recommande s'il y a lieu. Une version modèle ne vient qu'après la tentative du consultant. Raison : un assistant qui donne la réponse améliore l'exercice et dégrade la compétence sans IA, ce que ce skill doit éviter.
- Tout texte écrit par le skill dans le fichier de storyline porte la marque `[rédigé par le skill]`, jusqu'à ce que le consultant le reprenne à son compte.
- Aucun chiffre, aucune source, aucune citation inventés. Un manque s'écrit `[SOURCE REQUISE : ce qui manque]`.
- Les cadres se citent avec leur étiquette de fiabilité (`references/cadres.md`). Ne jamais attribuer une méthode à un cabinet nommé sans source documentée.
- Une explication complète d'un cadre, alternatives et compromis compris, ne vient qu'après le choix du consultant. Avant, les alternatives suivent le gabarit neutre d'`angles` (`references/explain.md`, règle de moment).
- Répondre dans la langue du consultant.

## Routage

| Commande | Rôle | Lire |
|---|---|---|
| `create` | Parcours complet en mode coach, étapes 0 à 7 | `references/create.md` |
| `create express` | Même parcours, le skill rédige ; seule l'étape 2 bloque | `references/create.md` |
| `review [fichier]` | Diagnostic d'une storyline ou d'un deck existant, sans réécriture | `references/review.md` |
| `angles` | Deux ou trois angles comparés, sans recommandation | `references/angles.md` |
| `explain [étape \| cadre]` | Explique les cadres d'une storyline : où, pourquoi, ce qu'ils mettent en avant, alternatives et compromis | `references/explain.md` |
| `export` | Conversion du fichier de storyline vers le format d'un générateur de slides | `references/export.md` |

- **Sans argument :** chercher un fichier `storyline-*.md` dans le dossier de mission. S'il existe, proposer de reprendre à l'étape notée dans son en-tête. Sinon, présenter les six commandes en une ligne chacune et attendre. Ne rien lancer seul.
- **Demande claire en langage naturel :** router directement quand le verbe dit construire ou relire. « Construis la storyline de mon COPIL » mène à `create`. « Relis la storyline de Paul » mène à `review`. « Je ne sais pas par quel bout prendre ce sujet » mène à `angles`. « Pourquoi une pyramide ici ? » ou « explique-moi la storyline de Paul » mène à `explain`.
- **Demande vague ou deux commandes possibles** (« aide-moi sur mon comité », sans dire s'il faut construire ou relire) : présenter les commandes en une ligne chacune et poser une seule question pour trancher, par exemple « tu pars de zéro ou tu as déjà un deck à relire ? ». Ne rien lancer avant la réponse.

## Passe de clarté

Avant de rendre une storyline (`create`, étape 7) ou une revue, faire une passe d'écriture avec le skill `clarity`, ou `deslop` (mode `text`) à défaut : `references/passe-clarte.md`. En coach et en revue, elle signale sans réécrire.

## Fichier de travail

La storyline vit dans `storyline-<livrable>.md`, dans le dossier de mission, avec son `# Lexique` : les termes du client retenus pour toute la storyline. Son format est dans `references/gabarit-storyline.md`. Le fichier porte l'état : le mode, l'étape, le contexte, l'angle et les points ouverts. Toute commande commence par le lire s'il existe ; sinon `create` le crée dès qu'il a du contexte, sans demander, y compris quand le consultant reprend à une étape avancée. Toute commande le relit juste avant chaque écriture pour garder les modifications du consultant, et le met à jour avant de rendre la main.

## Auto-amélioration

- Quand le consultant ou son manager corrige une étape, un test ou un pattern, mettre à jour le fichier de référence concerné pour que la correction tienne, pas seulement pour ce passage.
- Quand une règle dure émerge (« toujours », « jamais »), l'ajouter dans la section Règles communes ci-dessus.
- Quand une storyline réelle est jugée bonne ou exemplairement faible, proposer de l'anonymiser et de l'ajouter comme cas dans `evals/`.
- Après chaque ajout, faire le test de suppression : retirer ce qui ne change plus le comportement.
