# Gabarit du fichier de storyline

Format du fichier `storyline-<livrable>.md`. Le skill crée ce fichier à l'étape 0 de `create`, le met à jour à chaque étape et le relit à chaque reprise. `review` le lit tel quel. `export` le convertit.

## Règles

- Un fichier par livrable. Nom : `storyline-<livrable>.md`, livrable en minuscules sans accent (`storyline-copil-2.md`, `storyline-reco-finale.md`).
- Identifiants stables entre crochets. On ne renumérote jamais : un élément supprimé laisse un trou.
- `[rédigé par le skill]` en fin de ligne sur tout texte que le skill a écrit. Le consultant retire la marque quand il reprend le texte à son compte. `export` conserve la marque.
- Une preuve porte un statut : `acquise` (donnée en main, source citée), `a_rechercher` (on sait quoi chercher), `hypothese` (affirmation à tester, rien en main). Elle peut porter en plus le drapeau `eliminatoire` : si elle tombe, son argument porteur tombe avec elle.
- Un argument porteur reçoit un verdict quand ses preuves arrivent : `confirme`, `revise` (vrai avec une autre taille, un autre périmètre ou un autre délai) ou `refute`, avec une note d'une ligne et sa source. Pas de verdict tant qu'aucune preuve n'est en main.
- Les chiffres ne s'écrivent qu'avec leur source. Sinon `[SOURCE REQUISE : ...]`.

## Forme

```markdown
---
storyline:
  livrable: "COPIL n°2"
  mode: coach                 # coach | express
  etape: 4                    # dernière étape atteinte, 0 à 7
  mise_a_jour: 2026-12-09
contexte:                     # six variables, voir contexte.md
  decideur:           { valeur: "DG et DAF de Velora", statut: confirmee, source: "brief p.1" }
  decision_attendue:  { valeur: "Arbitrer entre deux scénarios de refonte", statut: confirmee, source: "" }
  croyance_actuelle:  { valeur: "Le DAF pense que la refonte coûte trop cher", statut: supposee, source: "CR kick-off" }
  resistance:         { valeur: "forte côté DAF", statut: extraite, source: "CR kick-off" }
  format:             { valeur: "deck présenté, 45 min", statut: confirmee, source: "" }
  moment_livrable:    { valeur: "milieu de mission, COPIL intermédiaire", statut: confirmee, source: "" }
cadrage:                      # étape 1, voir create.md
  criteres_succes: "Le DAF valide un scénario qui tient dans 3 M€ sur trois ans"
  hors_perimetre: "Refonte du SI finance ; changement d'éditeur CRM"
  precision_attendue: "chiffre sourcé à 10 % près pour le budget"
angle:
  cadre: pyramide             # pyramide, bluf, memo, scipab, monroe, bab, psb, sparkline, options, roadmap, diagnostic, recommandation
  introduction: scqa          # scqa | aucune
  ordre: direct               # direct | indirect
  regroupement: structure     # temps | structure | degre (pyramide seulement)
  justification_consultant: "Le DAF attend un chiffre, je le donne d'entrée."
  angles_proposes: []         # rempli par la commande angles : [{id, these}]
  recommandation_skill: "pyramide, ordre direct : décideur pressé, format présenté" # donnée après le choix du consultant
points_ouverts:
  - { id: po1, etape: 5, test: "un message par slide", constat: "A2.1 porte deux messages", statut: ouvert }
---

# Question directrice

Quel scénario de refonte Velora doit-elle engager d'ici mars, à budget constant ?

# Réponse

Engager le scénario B : il tient dans le budget et livre 80 % des gains en douze mois (source : modèle v2, onglet Gains).

## Ouverture

### [o1] Le coût du système actuel augmente plus vite que l'activité
> rôles : situation, complication

- [o1.a] Coûts de run 2023 à 2026 {preuve : a_rechercher}

## [A1] Le scénario B tient dans le budget
> court : Budget

### [A1.1] Le scénario B coûte 30 % de moins que le scénario A sur trois ans
- [A1.1.a] Chiffrage comparé des deux scénarios {preuve : hypothese}

## [A2] Le scénario B livre l'essentiel des gains en douze mois
> court : Gains

> verdict : confirme, 80 % des gains atteints au mois 12 dans le modèle v2 (source : modèle v2, onglet Gains)

### [A2.1] ...
- [A2.1.a] Courbe de gains par lot {preuve : acquise, eliminatoire}

## Conclusion

### [c1] Valider aujourd'hui le lancement du scénario B
> rôles : decision

- [c1.a] Jalon : coût de reprise des données, seuil [SOURCE REQUISE : seuil issu du chiffrage], contrôlé fin du lot 1 ; au-delà, revenir au pilote régional

## Annexes

### [x1] Hypothèses du chiffrage
> soutient : A1.1

### [x2] Ce que nous n'avons pas creusé
> rôles : ecartees

- [x2.a] Renégociation du contrat de l'intégrateur {elague : importance haute, influence faible, contrat signé jusqu'en 2028}

# Lexique

- **Scénario B** : refonte par lots, sur l'outil actuel (source : CR kick-off). _Éviter_ : option 2, scénario lot par lot.
- **Coût de run** : coût annuel d'exploitation du SI commercial. _Éviter_ : TCO, coût récurrent.

# Cadres mobilisés

| Étape | Cadre ou test | Pourquoi ici | Met en avant | Alternative et compromis | Fiabilité |
|---|---|---|---|---|---|
| 2 | ABT (Olson, 2015) | le DAF résiste, il faut une tension explicite | la tension entre coût et inaction | What / So what / Now what : plus neutre, mais la tension disparaît | [DOC] |
| 3 | Pyramide et SCQA (Minto) | décideurs pressés, deck présenté de 45 min | la réponse dès la première slide | SCIPAB : chiffre l'inaction, mais allonge l'ouverture | [DOC] pour l'origine |

# Robustesse

- Contre-argument le plus fort : ... Réponse : ...
- Pré-mortem : ...
- Alternative la plus forte : ... Pourquoi la recommandation la bat : ...
- Coûts et contraintes connus : ... La recommandation tient-elle avec eux : ...
- Seuil de bascule : la recommandation tient tant que ... [SOURCE REQUISE : ...]
- Calibrage : titres qui affirment plus que leurs preuves : ...
- Constats rangés : corps ... ; annexe ... ; écartés ... (raison)

# Historique

- 2026-12-09, étape 2 : pensée directrice reformulée après l'entretien DAF.
```

## Correspondance des niveaux

| Niveau | Syntaxe | Sens |
|---|---|---|
| Pensée directrice | `# Réponse` | une phrase, une affirmation réfutable |
| Argument porteur | `## [An] Texte` | un pilier de la pyramide, 3 à 5 en pratique |
| Slide | `### [An.m] Titre d'action` | une phrase complète qui dit la conclusion de la slide |
| Verdict | `> verdict : confirme \| revise \| refute, note (source)` | sous un argument porteur, une fois ses preuves en main |
| Preuve | `- [An.m.x] Texte {preuve : statut}` ou `{preuve : statut, eliminatoire}` | ce qui doit être vrai, et la donnée qui le prouve |
| Lexique | `- **Terme** : définition (source). _Éviter_ : synonymes` | termes du client retenus pour toute la storyline |
| Slide de tête | `### [An.0] Titre` avec `> rôles : tete` | livrable long : ouvre la section, dit sa réponse, liste ses sous-hypothèses |
| Branche écartée | `- [xN.x] Texte {elague : importance, influence, raison}` | sous-hypothèse écartée à l'élagage, en annexe |
| Zones sans pilier | `## Ouverture`, `## Conclusion`, `## Annexes` | introduction (SCQA), décision demandée, matériel d'appui |
