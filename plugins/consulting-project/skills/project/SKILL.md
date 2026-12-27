---
name: project
description: >
  Pour démarrer ou faire vivre un projet ou une mission de conseil avec Claude (Cowork ou Claude
  Code). Quatre modes : init (ouvrir ou reprendre un projet : pilote CLAUDE.md, suivi
  claude_tasks/TODO.md, mémoire partagée), memory (lire et écrire la mémoire du projet : décisions,
  synthèses de jalon, logs, health-check ; lire les décisions actives avant de réécrire un
  livrable), lint (vérifier la conformité du dossier projet), claude-md (auditer et alléger un
  CLAUDE.md projet trop long). Déclencheurs : "initialise le projet", "init projet", "setup projet",
  "mets en place le suivi", "on part de zéro sur ce dossier", "mémoire partagée", "reprenons", "on
  en était où", "acte cette décision", "synthèse de jalon", "vérifie la mémoire du projet",
  "operator run", "lint projet", "le dossier est-il conforme", "audit projet", "check project
  setup", "audit CLAUDE.md", "mon CLAUDE.md est trop long", "refactor CLAUDE.md". Ne parse pas un
  dossier de documents client (autre skill) et ne vise jamais le ~/.claude/CLAUDE.md global.
---

# Projet

Un seul skill pour le cycle de vie d'un projet Claude : ouvrir ou reprendre le projet, tenir sa mémoire, vérifier son dossier, alléger son `CLAUDE.md`. Il remplace les anciens skills `project-init` (mode `init`), `project-memory` (mode `memory`), `project-lint` (mode `lint`) et `instructions-audit` (mode `claude-md`).

## Routage

| Mode | Rôle | Lire |
|---|---|---|
| `init` | Initialiser un projet (pilote `CLAUDE.md`, `claude_tasks/TODO.md`, mémoire) ou le reprendre s'il existe déjà | `references/init/procedure.md` |
| `memory` | Lire ou écrire la mémoire 3 couches : décisions, synthèses, logs, lint de mémoire, routines | `references/memory/procedure.md` |
| `lint` | Auditer la conformité structurelle du dossier projet, proposer et appliquer les corrections | `references/lint/procedure.md` |
| `claude-md` | Auditer puis refactorer un `CLAUDE.md` projet trop long | `references/claude-md/procedure.md` |

Charger uniquement les fichiers du mode choisi. Les autres restent fermés.

## Choisir le mode

- **Démarrer ou reprendre un projet** ("initialise", "reprenons", "on en était où") : `init`. Le mode décide seul entre initialisation et reprise selon la présence d'un `CLAUDE.md`.
- **Lire ou écrire des décisions, des synthèses, des logs**, ou lancer un health-check ou un operator run de la mémoire : `memory`.
- **Vérifier le dossier projet** (structure, conformité, onboarding d'un nouveau membre) : `lint`.
- **`CLAUDE.md` trop long, audit ou refactor du `CLAUDE.md`** : `claude-md`. Il vise les `CLAUDE.md` de projet, jamais le `~/.claude/CLAUDE.md` global.
- **Demande ambiguë** : poser une seule question pour trancher (par exemple "tu ouvres un projet, tu notes une décision ou tu vérifies le dossier ?"), puis charger le mode. Ne rien lancer avant la réponse.

## Enchaînements

- `init` s'appuie sur `memory` : à l'étape de bâtir le substrat, charger `references/memory/procedure.md` et exécuter `init_memory`. En reprise, `init` lit le substrat avec les opérations de lecture de `memory`.
- `lint` délègue la santé du substrat à `lint_memory` : charger `references/memory/procedure.md` pour cette seule partie. Si le `CLAUDE.md` dépasse la cible de lignes, `lint` propose le mode `claude-md` et ne le lance qu'après confirmation.
- Un agent ou un autre skill qui doit lire les décisions actives avant de modifier un livrable charge `memory` et appelle `read_active_decisions`.

## Hors périmètre

Analyser un dossier de documents client (PDF, DOCX, PPTX, XLSX) et en faire un miroir Markdown se fait avec le skill séparé `folder-analyzer-optimizer`. Le mode `init` le propose à l'étape 3.
