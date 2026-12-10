# Patterns de storyline par type de livrable

Lu à l'étape 3 de `create` et par `angles`. Ces patterns sont une synthèse de pratique courante du conseil, sans source primaire de cabinet [PRATIQUE COURANTE]. Ce sont des points de départ à challenger, pas des gabarits obligatoires. Si l'équipe a ses propres patterns, ils remplacent ceux-ci.

| Livrable | Question directrice typique | Structure typique | Pièges |
|---|---|---|---|
| Cadrage, kick-off | Que doit-on résoudre, pour qui, avec quel critère de succès ? | Contexte, question clé, périmètre et hors-périmètre, hypothèses initiales, approche, gouvernance, planning, risques | Planning sans question ; hypothèses cachées ; pas de critère de succès |
| Diagnostic | Où en est-on vraiment, et quels 3 à 5 écarts comptent ? | Réponse en tête, constats groupés par enjeu (pas par source), causes, implications | Liste de constats ; descriptif sans « so what » ; ordre des entretiens |
| COPIL intermédiaire | Qu'avons-nous appris, qu'est-ce qui change, quelles décisions aujourd'hui ? | Rappel de la question, confirmé et infirmé, impacts, décisions demandées, suite | Récit « nous avons fait X puis Y » ; aucune décision ; surprise pour le sponsor |
| Recommandation finale | Que doit faire le client, pourquoi, à quel coût et quel risque ? | Résumé exécutif en réponse, 3 raisons parallèles, plan, risques | Recommandation diluée ; arguments non hiérarchisés ; résumé et corps incohérents |
| Options, note de décision | Laquelle des options choisir, selon quels critères ? | Décision demandée, critères, comparaison, recommandation, conditions | Options non comparables ; critères posés après coup ; pas de recommandation |
| Business case | L'investissement crée-t-il assez de valeur face au coût et au risque ? | Enjeu, hypothèses clés, bénéfices et coûts, sensibilité, recommandation | Hypothèses enfouies ; un seul scénario ; bénéfices non attribuables |
| Roadmap de transformation | Quoi, dans quel ordre, avec quels jalons, porté par qui ? | Ambition, séquence par vagues et dépendances, gouvernance, risques, premiers gains | Gantt sans logique de choix ; tout en parallèle ; pas de responsables |
| Due diligence | La cible vaut-elle le prix, et quels signaux d'alerte changent la décision ? | Thèse d'investissement, signaux d'alerte, valeur, risques, conditions | Exhaustivité au lieu de matérialité ; risques non quantifiés |
| Proposition commerciale | Pourquoi nous, pour ce problème, avec cette approche ? | Problème reformulé, approche, équipe, références, budget | Centrée sur le cabinet ; recopie du cahier des charges ; pas d'angle |
| Benchmark | Où se situe le client face à ses pairs, et que faire de l'écart ? | Pairs justifiés, position, enseignements, implications | Tableau sans lecture ; pairs non pertinents |
| Note de changement | Que doivent comprendre, ressentir et faire les destinataires ? | Pourquoi maintenant, ce qui change pour qui, ce qu'on attend, soutien, calendrier | Écrite du point de vue du projet ; jargon ; pas d'action pour le destinataire |
| Stratégie data ou IA | Quelle valeur pour quelles priorités métier, avec quels prérequis ? | Ambition liée à la stratégie, cas d'usage priorisés, prérequis (données, organisation, risques), roadmap | Catalogue de cas d'usage ; technologie d'abord ; pas de lien valeur et décision |
| Diagnostic ou recommandation longue (30 slides et plus) | Que doit décider le client, et quelles 3 à 5 questions faut-il trancher pour y arriver ? | Résumé exécutif (un item par section), une section par argument porteur ouverte par sa slide de tête, preuves codées, mise en œuvre en dernier, annexe dans l'ordre des sections | Résumé qui liste des slides au lieu des sections ; section sans réponse en tête ; tout gardé, rien d'écarté ; annexe en vrac |
| Note au conseil | Quelle décision ou information, et quel risque à ne rien faire ? | Une page : enjeu, recommandation, raisons, risques, décision demandée | Trop de détail ; décision implicite ; jargon opérationnel |

## Livrables longs

S'applique à partir de 30 slides environ. Grammaire de pratique courante [PRATIQUE COURANTE], appuyée sur l'arbre d'hypothèses de Conn & McLean [SECONDAIRE] (`cadres.md`).

- Les 3 à 5 arguments porteurs sont les sections. Chaque item du résumé exécutif annonce une section, jamais une slide isolée.
- Chaque section s'ouvre sur une slide de tête (`> rôles : tete`) : elle dit la réponse de la section et liste ses sous-hypothèses gardées, avec leur identifiant. Les slides de preuve qui suivent reprennent cet identifiant, pour que le décideur sache à tout moment quelle branche il lit.
- Avant les slides de preuve, chaque sous-hypothèse est notée importance × influence (`cadres.md`, « Arbre d'hypothèses et élagage »). Les écartées vont en annexe dans une slide « Ce que nous n'avons pas creusé », une ligne par branche avec sa raison. Le décideur voit ainsi que le périmètre a été choisi, pas oublié.
- Ordre des sections : contexte et point de départ, taille de l'enjeu, analyses par branche, implications, mise en œuvre en dernier.
- L'annexe suit l'ordre des sections : branches écartées, méthode, hypothèses de chiffrage, compléments.
- Une section qui dépasse une quinzaine de slides se coupe en sous-sections, chacune avec sa slide de tête.

## Moment de la mission

- Début : la pensée directrice est une hypothèse, la storyline sert à orienter le travail.
- Milieu : la storyline dit ce qui est confirmé et infirmé. Chaque argument dont les preuves sont en main porte un verdict (`create.md`, section 5). Si une preuve contredit la pensée directrice, la reformuler.
- Fin : la storyline est une recommandation, chaque argument porteur a ses preuves `acquise` et un verdict. Si la décision engage des ressources, l'audit de décision est fait et ses jalons sont dans la conclusion.
