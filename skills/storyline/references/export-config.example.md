# Modèle de configuration d'export

Copier le bloc YAML dans un fichier `storyline-export.yaml` (dossier de mission) ou à un chemin déclaré dans le `CLAUDE.md` du projet (`Storyline export : <chemin>`). Remplacer les valeurs par celles du générateur cible. Ce modèle décrit un générateur fictif.

```yaml
cible: "Générateur de slides fictif"
fichier_sortie: "storyline.md"

# En-tête de sortie : champ cible <- chemin dans le fichier de storyline
entete:
  cadrage.question: question_directrice          # texte sous "# Question directrice"
  cadrage.audience: contexte.decideur.valeur
  cadrage.livrable: storyline.livrable
  cadrage.mission: null                          # null : demander au consultant
  methode: angle.cadre                           # traduit par la table "cadres"
  introduction: angle.introduction
  ordre_regroupement: angle.regroupement

# Cadres : identifiant du skill -> valeur attendue par le générateur
# Un cadre absent ou à null bloque l'export et déclenche une question.
cadres:
  pyramide: pyramide
  bluf: bluf
  options: options
  roadmap: roadmap
  sparkline: duarte
  monroe: monroe
  scipab: null
  memo: null

# Statuts de preuve : statut du skill -> statut du générateur
statuts_preuve:
  acquise: acquise
  a_rechercher: a_rechercher
  hypothese: a_rechercher

# Identifiants : garder ceux du skill, ou renuméroter
identifiants:
  renumeroter: true
  argument: "p{n}"        # A1 -> p1
  slide: "d{n}"           # numérotation continue de toutes les slides
  preuve: "{slide}.{lettre}"

# Marque des textes écrits par le skill
marque_skill: "[rédigé par le skill]"

# Ce que le générateur attend en plus et que le skill ne produit pas
a_completer_par_le_generateur:
  - "registre des chiffres et des sources"
```
