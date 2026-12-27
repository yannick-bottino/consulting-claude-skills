---
name: deslop
description: >
  Trois modes contre les marqueurs d'écriture et de design IA. Mode text : relit un texte (mail,
  post, note, proposition, synthèse) avant envoi, signale les tournures IA, les faits douteux et les
  écarts de voix. Mode deck-audit : audite un deck existant (PPTX, Keynote, Google Slides, Gamma,
  Copilot), slide par slide, marqueurs forts d'abord. Mode deck-build : construit un deck, ou rédige
  le prompt à coller dans Gamma, Copilot ou ChatGPT. Déclencheurs : "de-slop", "slop check", "relis
  ce texte", "ça fait trop IA", "humanise ça", "c'est bon à envoyer", "check this before it ships",
  "does this sound human", "audite mon deck", "audit my deck", "mes slides font IA", "relis mon
  deck", "fais un deck", "fais des slides", "build the deck", "prépare le deck pour le comité",
  "prompt pour Gamma", "instructions pour Copilot". Détecte et suggère, ne corrige que sur demande.
  N'invente jamais un chiffre, une source ou un cas.
---

# Deslop

Un skill, trois modes. Chaque mode a sa méthode, ses points de contrôle et ses références. Ne charger que les fichiers du mode retenu.

## Routage

| Mode | Pour quoi | Charger |
|---|---|---|
| `text` | Relire un texte avant envoi : tournures IA, faits, voix, adéquation à ton contexte. Tableau de résultats | `references/text/procedure.md` |
| `deck-audit` | Auditer un deck existant, slide par slide, tableau classé par rang de signal | `references/deck-audit/procedure.md` |
| `deck-build` | Construire un deck, ou rédiger le prompt à coller dans un outil de slides | `references/deck-build/procedure.md` |

Chaque `procedure.md` renvoie à ses propres fichiers (`checks/`, `contexts/`, `tells.md`, `prompt-a-coller.md`, etc.), tous dans le dossier du mode. Les chemins qu'il cite sont déjà relatifs à la racine du skill.

## Choisir le mode

Le mode se déduit de ce que l'utilisateur apporte, pas de ses mots seuls.

| Ce que l'utilisateur apporte ou demande | Mode |
|---|---|
| Un texte : mail, post, note, proposition, synthèse, réponse, document rédigé | `text` |
| Un deck existant (PPTX, Keynote, Google Slides, export Gamma, Copilot ou ChatGPT) à relire ou à contrôler avant présentation | `deck-audit` |
| « Fais un deck », « fais des slides », un deck à produire, un prompt pour Gamma, Copilot ou ChatGPT | `deck-build` |

- **Ambigu** (par exemple un document Word qui prépare un deck, ou « relis ça » sans pièce jointe claire) : poser une seule question, du type « tu veux relire un texte, auditer un deck existant ou en construire un ? ». Ne rien lancer avant la réponse.
- **Deux modes enchaînés** (construire puis auditer) : finir le premier mode, puis charger le second. Ne jamais charger deux modes en même temps.
- **Texte d'un deck** (les titres collés sans les slides) : `text` si la demande est de relire les phrases, `deck-audit` si elle est de juger le deck.

## Règles communes aux trois modes

- Détecter et signaler d'abord. Ne rien éditer ni réécrire sans demande explicite (« corrige », « applique », « fix it »).
- Aucun chiffre, aucune source, aucune citation, aucun cas inventés. Un manque s'écrit `[DATA NEEDED: ...]` ou `[SOURCE NEEDED: ...]`.
- Un passage propre est un résultat normal. Ne jamais inventer un constat pour paraître complet.
- Respecter la langue du contenu relu ou produit. Aucun tiret cadratin dans les comptes rendus.
- Respecter les points de contrôle humains de chaque mode : ils sont dans son `procedure.md`.

## Hors périmètre

- Le fond de l'argument d'un livrable : renvoyer à `deliverable-panel-review` (plugin `consulting-tools`).
- Le fil narratif d'un deck avant toute slide : renvoyer à `storyline` (même plugin).
