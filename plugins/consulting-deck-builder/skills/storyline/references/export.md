# Commande `export`

Convertit le fichier de storyline vers le format d'entrée d'un générateur de slides. Le format cible n'est pas codé ici : il vient d'un fichier de configuration local. Sans configuration, l'export rend un format neutre.

## 1. Trouver la configuration

Chercher dans cet ordre, s'arrêter au premier trouvé :
1. Une ligne `Storyline export : <chemin>` dans le `CLAUDE.md` du projet.
2. Un fichier `storyline-export.yaml` dans le dossier de mission.
3. La variable d'environnement `STORYLINE_EXPORT_CONFIG`.

Rien trouvé : faire l'export neutre (section 3) et dire en une phrase qu'aucune configuration n'a été trouvée, avec les trois emplacements possibles. Modèle de configuration : `export-config.example.md`.

## 2. Export configuré

1. Lire la configuration. Elle donne : le nom du fichier de sortie, la correspondance des champs d'en-tête, des cadres, des statuts de preuve, et la forme des identifiants.
2. Contrôler avant d'écrire :
   - Un cadre ou un statut absent de la correspondance : ne pas deviner. Le lister et demander la valeur cible au consultant.
   - Des points ouverts encore `ouvert` : les lister. Demander si l'on exporte quand même. Ne pas les cacher.
   - Des preuves `hypothese` : les lister, elles partent avec le statut prévu par la configuration.
   - Le drapeau `eliminatoire` et les lignes `> verdict` : les transmettre si la configuration leur donne une cible ; sinon les garder dans le fichier de storyline et le dire.
   - Un argument `revise` ou `refute` dont le titre n'a pas changé : le lister comme un point ouvert, l'export ne le corrige pas.
3. Écrire seulement les sections que le format cible connaît : `# Lexique`, `# Cadres mobilisés`, `# Robustesse` et `# Historique` restent dans le fichier de storyline. Écrire le fichier de sortie à côté du fichier de storyline. Ne jamais écraser un fichier existant sans le montrer et demander.
4. Conserver la marque `[rédigé par le skill]` sur chaque ligne qui la porte, sauf si la configuration indique un autre marqueur. Raison : ce que le skill a écrit doit rester visible en aval.
5. Si la configuration renumérote les identifiants, ajouter en fin de fichier un commentaire HTML avec la table de correspondance (`A1 -> p1`, `A1.1 -> d2`), pour que les commentaires de revue restent traçables.
6. Rendre au consultant : le chemin écrit, les écarts traités, ce que le générateur devra compléter lui-même (par exemple un registre des chiffres).

## 3. Export neutre (sans configuration)

Écrire `storyline-<livrable>.export.md` :
- l'en-tête du fichier de storyline sans `points_ouverts` ni `angles_proposes`, mais avec un champ `points_ouverts_restants` (nombre) ;
- le corps tel quel, à partir de `# Question directrice`, sans `# Lexique`, `# Cadres mobilisés`, `# Robustesse` ni `# Historique`.

Ne pas demander de confirmation avant d'écrire l'export neutre, même avec des points ouverts : c'est un fichier local. L'écrire, puis dire dans la réponse combien de lignes portent la marque `[rédigé par le skill]` et qu'elles la gardent, et lister les points encore `ouvert` et les preuves `hypothese`.

Ce format reste lisible par un humain et par n'importe quel générateur qu'on configurera plus tard.
