---
storyline:
  livrable: "COPIL n°2"
  mode: express
  etape: 7
  mise_a_jour: 2026-12-09
contexte:
  decideur:           { valeur: "DG et DAF de Velora", statut: confirmee, source: "brief" }
  decision_attendue:  { valeur: "Choisir un scénario de refonte", statut: confirmee, source: "" }
  croyance_actuelle:  { valeur: "Le DAF pense que la refonte coûte trop cher", statut: confirmee, source: "CR kick-off" }
  resistance:         { valeur: "forte côté DAF", statut: confirmee, source: "" }
  format:             { valeur: "deck présenté, 45 min", statut: confirmee, source: "" }
  moment_livrable:    { valeur: "milieu de mission, COPIL intermédiaire", statut: confirmee, source: "" }
angle:
  cadre: pyramide
  introduction: scqa
  ordre: direct
  regroupement: structure
  justification_consultant: "Le DAF attend la réponse d'entrée."
  angles_proposes: []
points_ouverts:
  - { id: po1, etape: 5, test: "un message par slide", constat: "A2.1 porte deux messages", statut: ouvert }
  - { id: po2, etape: 6, test: "contre-argument", constat: "objection du DAF sur le coût non traitée", statut: ouvert }
  - { id: po3, etape: 4, test: "MECE", constat: "A1 et A3 se recouvrent", statut: traite }
---

# Question directrice

Quel scénario de refonte Velora doit-elle engager d'ici mars, à budget constant ?

# Réponse

Engager le scénario B, qui tient dans le budget et livre l'essentiel des gains en douze mois.

## Ouverture

### [o1] Le coût du SI commercial augmente plus vite que l'activité [rédigé par le skill]
> rôles : situation, complication

- [o1.a] Coûts de run 2023 à 2026 {preuve : a_rechercher}

## [A1] Le scénario B tient dans le budget
> court : Budget

### [A1.1] Le scénario B coûte moins cher que le scénario A sur trois ans [rédigé par le skill]
- [A1.1.a] Chiffrage comparé des deux scénarios {preuve : hypothese}

## [A2] Le scénario B livre l'essentiel des gains en douze mois
> court : Gains

### [A2.1] Les gains arrivent dès la première vague et les équipes sont prêtes
- [A2.1.a] Plan de déploiement par vague {preuve : a_rechercher}

## Conclusion

### [c1] Valider aujourd'hui le lancement du scénario B
> rôles : decision

# Cadres mobilisés

| Étape | Cadre ou test | Pourquoi ici | Met en avant | Alternative et compromis | Fiabilité |
|---|---|---|---|---|---|
| 2 | ABT (Olson, 2015) | le DAF résiste sur le coût | | | [DOC] |
| 3 | Pyramide et SCQA (Minto) | DAF qui attend la réponse d'entrée, deck de 45 min | | | [DOC] pour l'origine |

# Robustesse

- Contre-argument le plus fort : le DAF jugera le chiffrage trop optimiste. Réponse : à construire.

# Historique

- 2026-12-09, étape 7 : export demandé.
