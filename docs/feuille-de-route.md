# Feuille de route — DJIBOUTI IS FAHAN

**Version :** 1.0 — plan indicatif  
**Statut :** à ajuster selon les ressources humaines, les données, le matériel et les partenariats.

## 1. Objectif de la feuille de route

Organiser le passage du cadrage à un prototype vérifiable, puis à un MVP limité et évalué. Le calendrier n'est pas une promesse de livraison : chaque phase dépend de critères de sortie.

## 2. Phases proposées

| Phase | Activités principales | Livrables | Condition de passage |
|---|---|---|---|
| 0 — Gouvernance | Confirmer besoins, rôles, consentement, licences et périmètre. | Cahier des charges validé, registre des décisions. | Responsabilités et risques clarifiés. |
| 1 — Faisabilité linguistique | Inventorier corpus et modèles pour chaque langue et tâche. | Matrice ressources/licences/performances attendues. | Au moins un parcours technique légalement testable. |
| 2 — Socle logiciel | Initialiser API, interface, base, stockage privé et CI. | Prototype installable et documenté. | Tests essentiels et contrôle d'accès opérationnels. |
| 3 — Premier pipeline ASR | Import audio, tâche asynchrone, transcription et correction. | Démonstrateur ASR pour une langue ou un périmètre précis. | Évaluation documentée et erreurs traçables. |
| 4 — Traduction | Tester les directions prioritaires et intégrer celles qui satisfont les critères. | Prototype MT et rapport par direction. | Validation linguistique du périmètre activé. |
| 5 — Administration et corpus | Gestion des rôles, annotations, provenance et consentement. | Atelier de validation et documentation des données. | Processus de gouvernance testé. |
| 6 — Pré-pilote | Sécurité, tests de charge adaptés, retours utilisateurs et documentation. | Version pilote privée et rapport d'incidents. | Décision formelle de poursuivre, corriger ou suspendre. |
| 7 — Extension | Étudier TTS, mobile, mode hors ligne et temps réel. | Études de faisabilité et prototypes séparés. | Qualité, droits et coûts jugés acceptables. |

## 3. Priorisation du MVP

### Priorité 1
- Dépôt audio privé.
- Sélection de la langue.
- Transcription avec un modèle évalué.
- Correction manuelle.
- Suivi de statut et export.
- Documentation des limites.

### Priorité 2
- Traduction de directions sélectionnées après tests.
- Atelier de validation.
- Administration des utilisateurs et corpus.
- Rapports de qualité.

### Priorité 3
- Synthèse vocale.
- Application mobile.
- Traitement quasi temps réel.
- Fonctionnement hors ligne partiel.
- API publique avec quotas.

## 4. Jalons de gouvernance

- Jalon A : validation du périmètre et des rôles.
- Jalon B : validation des droits des données et modèles.
- Jalon C : validation du protocole d'évaluation.
- Jalon D : démonstration du prototype et revue sécurité.
- Jalon E : décision documentée de lancer un pilote.
- Jalon F : bilan du pilote et décision d'extension.

## 5. Indicateurs de suivi du projet

- Livrables acceptés / livrables planifiés.
- Issues ouvertes, résolues et en attente.
- Tests automatisés réussis.
- Langues et tâches évaluées.
- Jeux de données dont provenance, licence et consentement sont documentés.
- Résultats de qualité par langue.
- Incidents de sécurité et actions correctives.
- Coût de calcul et temps de traitement.
- Nombre de contributeurs et de validateurs linguistiques actifs.

## 6. Gestion des changements

Toute évolution importante doit être proposée dans une issue GitHub. La proposition précise le besoin, les utilisateurs concernés, les langues touchées, les risques, les coûts et les critères d'acceptation. Les décisions importantes sont consignées dans le dépôt.

## 7. Conditions de réussite

- Participation réelle de locuteurs et relecteurs des quatre langues.
- Données utilisables avec droits vérifiés.
- Attentes réalistes et résultats mesurés.
- Protection des participants et des utilisateurs.
- Documentation claire et reproductibilité technique.
- Financement et ressources de calcul adaptés à l'ambition.

## 8. Première séquence de travail recommandée

1. Valider les documents de conception.
2. Établir l'inventaire des modèles et corpus par langue.
3. Sélectionner une première langue et un cas d'usage pilote sur la base de la faisabilité, sans exclure les autres langues de la vision globale.
4. Construire un prototype de transcription.
5. Mesurer les résultats sur un jeu de test autorisé.
6. Publier le rapport et décider de la suite.
