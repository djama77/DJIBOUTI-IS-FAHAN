# Protocole d'évaluation linguistique — DJIBOUTI IS FAHAN

**Version :** 1.0 — protocole initial  
**Statut :** seuils et jeux de test à définir après constitution des références.

## 1. Objectif

Mesurer de manière transparente les performances des systèmes ASR, MT et TTS en français, somali, arabe et afar. Les résultats doivent être ventilés par langue, direction, variante, domaine et conditions d'utilisation lorsque les données le permettent.

## 2. Principes méthodologiques

- Ne pas extrapoler les résultats d'une langue à une autre.
- Séparer les données d'entraînement, de validation et de test.
- Utiliser uniquement des données dont les droits et consentements sont documentés.
- Décrire la composition des échantillons.
- Faire relire les références par des locuteurs compétents.
- Conserver les versions des modèles, paramètres et scripts.
- Publier les limites et les cas d'échec.
- Éviter les comparaisons entre modèles lorsque les protocoles ou corpus diffèrent.

## 3. Évaluation ASR

### Mesures
- WER : taux d'erreur au niveau des mots.
- CER : taux d'erreur au niveau des caractères.
- Taux de fichiers traités avec succès.
- Latence et durée de traitement.
- Analyse qualitative des erreurs : noms propres, nombres, emprunts, bruit, accents et segmentation.

### Précautions
Les conventions de normalisation doivent être fixées avant le calcul : ponctuation, casse, chiffres, variantes orthographiques, hésitations et mots partiellement audibles. Les règles peuvent varier selon les langues et doivent être documentées. Pour l'arabe, les choix concernant les diacritiques et variantes de normalisation doivent être explicités.

## 4. Évaluation MT

Les douze directions théoriques doivent être considérées comme douze tâches distinctes. Une direction n'est activée qu'après évaluation suffisante.

### Mesures automatiques candidates
- chrF ;
- BLEU, lorsque les conditions d'utilisation sont adaptées ;
- autres métriques sémantiques après vérification de leur pertinence pour les langues concernées.

Les scores automatiques ne remplacent pas la lecture humaine. Les évaluateurs doivent apprécier :
- fidélité au sens ;
- omission et ajout d'informations ;
- fluidité ;
- terminologie ;
- noms propres et nombres ;
- registre et contexte ;
- respect des variantes linguistiques.

## 5. Évaluation TTS

Évaluer :
- intelligibilité ;
- exactitude de la prononciation ;
- naturel et prosodie ;
- stabilité de la voix ;
- qualité audio ;
- adéquation de la voix aux usages annoncés.

L'évaluation humaine doit inclure des locuteurs de la langue concernée. Les tests ne doivent pas se limiter à des textes simples ou à une seule variété.

## 6. Constitution des jeux de test

Pour chaque langue et chaque tâche :
1. Définir les domaines d'usage.
2. Établir des critères d'échantillonnage.
3. Obtenir les autorisations nécessaires.
4. Produire des références vérifiées.
5. Documenter les variantes et conditions d'enregistrement.
6. Séparer le test des données utilisées pour l'entraînement.
7. Contrôler les doublons et fuites entre ensembles.
8. Versionner le jeu de test.

Les tailles d'échantillon et objectifs chiffrés seront déterminés après une étude de faisabilité. Aucun score cible ne doit être annoncé sans base expérimentale.

## 7. Matrice de couverture

| Langue | ASR | MT entrante/sortante | TTS | État |
|---|---|---|---|---|
| Français | À tester | À tester pour chaque direction activée | À tester | Non évalué dans ce dépôt |
| Somali | À tester | À tester pour chaque direction activée | À tester | Non évalué dans ce dépôt |
| Arabe | À tester | À tester pour chaque direction activée | À tester | Non évalué dans ce dépôt |
| Afar | À tester | À tester pour chaque direction activée | À tester | Non évalué dans ce dépôt |

Statuts recommandés : **non évalué**, **expérimental**, **en validation**, **validé pour un périmètre défini**, **suspendu**.

## 8. Évaluation humaine et gouvernance

- Recruter des évaluateurs compétents dans la langue et la variante testées.
- Fournir des consignes uniformes.
- Prévoir une double annotation pour un sous-échantillon.
- Arbitrer les désaccords et documenter les décisions.
- Rémunérer ou reconnaître équitablement le travail d'annotation selon les moyens du projet.
- Ne pas utiliser une annotation non vérifiée comme vérité de référence.

## 9. Rapport de résultats

Chaque rapport doit préciser :
- date et version ;
- modèle, poids et licence ;
- langue, variante et direction ;
- corpus et méthode d'échantillonnage ;
- nombre d'éléments évalués ;
- règles de normalisation ;
- métriques et résultats ;
- intervalles ou incertitudes lorsque calculables ;
- exemples d'erreurs expurgés de données personnelles ;
- limites et recommandations.

## 10. Règles d'activation en production

Une fonction ne doit être activée que si :
- les droits du modèle et des données sont vérifiés ;
- le jeu de test est suffisamment documenté ;
- les performances sont acceptables pour l'usage annoncé ;
- les limites sont visibles à l'utilisateur ;
- le suivi des erreurs et le retour utilisateur sont en place.

Pour les usages médicaux, judiciaires ou autres contextes à forts enjeux, le système ne remplace pas un professionnel qualifié et une validation humaine demeure nécessaire.
