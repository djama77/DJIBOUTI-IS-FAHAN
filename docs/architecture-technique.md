# Architecture technique cible — DJIBOUTI IS FAHAN

**Version :** 1.0 — proposition d'architecture  
**Statut :** à valider par un prototype technique.

## 1. Principes d'architecture

1. Modularité : ASR, traduction et TTS sont des services indépendants.
2. Traçabilité : chaque résultat identifie le modèle, sa version et les paramètres utiles.
3. Sécurité par défaut : fichiers privés, permissions côté serveur et secrets hors du dépôt.
4. Interopérabilité : API documentée et formats d'échange courants.
5. Évolutivité : possibilité de remplacer un modèle sans réécrire l'application.
6. Mesure : métriques de qualité et de performance propres à chaque langue.
7. Sobriété : commencer avec une architecture simple et ne distribuer les services que si le besoin le justifie.

## 2. Vue logique

```text
Navigateur / application mobile future
                 |
                 v
          API et authentification
                 |
        +--------+---------+
        |        |         |
        v        v         v
       ASR       MT        TTS
        |        |         |
        +--------+---------+
                 |
       Orchestrateur de tâches
                 |
       File de travaux asynchrones
                 |
        +--------+---------+
        |                  |
        v                  v
   PostgreSQL         Stockage objet
        |
        v
 Atelier d'annotation et d'administration
```

## 3. Technologies candidates

| Composant | Option initiale | Rôle |
|---|---|---|
| Frontend | React / Next.js | Interface web responsive et RTL. |
| Backend | Python / FastAPI | API, validation, authentification et orchestration. |
| Données relationnelles | PostgreSQL | Comptes, tâches, métadonnées et validations. |
| Stockage objet | MinIO ou service S3 compatible | Fichiers audio privés et exports temporaires. |
| File de tâches | Redis + Celery ou alternative | Traitements audio et IA longs. |
| IA | PyTorch et Transformers selon modèles retenus | Exécution des modèles. |
| Audio | FFmpeg et outils de détection de voix à sélectionner | Conversion, contrôle et segmentation. |
| Conteneurs | Docker Compose au démarrage | Environnement reproductible. |
| Tests | Pytest et tests frontend adaptés | Vérification automatisée. |
| CI | GitHub Actions | Lint, tests et contrôles de sécurité de base. |

Ces technologies sont des candidates, non des dépendances déjà installées. Le choix final dépendra des licences, des ressources matérielles et des compétences disponibles.

## 4. Services applicatifs

### API
Responsabilités : authentifier, vérifier les droits, valider les entrées, créer les tâches, exposer les statuts et fournir les résultats autorisés.

### Service ASR
Responsabilités : normaliser l'audio, appeler le modèle sélectionné, produire transcription et métadonnées, enregistrer les erreurs et la version du modèle.

### Service MT
Responsabilités : vérifier la direction, appliquer le modèle choisi, conserver la langue source et cible et associer la version du modèle au résultat.

### Service TTS
Responsabilités : vérifier la langue et la voix, générer l'audio, appliquer les règles d'accès et signaler les limites.

### Service de validation
Responsabilités : gérer les annotations, versions, validations, rejets et historiques de correction.

### Administration
Responsabilités : gérer utilisateurs, rôles, modèles, langues activées, corpus, journaux et indicateurs.

## 5. Flux de traitement audio

1. Le client transmet le fichier à l'API.
2. L'API vérifie identité, autorisation, format, taille et durée.
3. Le fichier est placé dans un stockage privé.
4. Une tâche est créée dans PostgreSQL.
5. Un message est ajouté à la file de traitement.
6. Le worker charge le fichier et exécute le pipeline.
7. Le résultat et les métadonnées sont enregistrés.
8. Le client récupère le statut et, si autorisé, le résultat.
9. Les fichiers temporaires sont supprimés selon la politique définie.

## 6. Modèle de données conceptuel

Entités candidates :

- User : identité technique, statut et paramètres.
- Role : rôle et permissions.
- Language : code, nom, script et statut de prise en charge.
- Model : tâche, fournisseur, version, licence, empreinte et statut.
- AudioAsset : emplacement privé, format, durée, taille et statut de consentement.
- ProcessingJob : type de tâche, langue, statut, dates et erreurs.
- Transcript : texte, segments, version et modèle utilisé.
- Translation : texte source, texte cible, langues et modèle utilisé.
- VoiceProfile : voix disponible et conditions d'utilisation ; aucune voix personnelle sans autorisation.
- Annotation : proposition, auteur, statut et historique.
- Dataset : provenance, licence, consentement, version et documentation.
- AuditEvent : action sensible, acteur, date et ressource concernée.

Les données identifiantes et les données de corpus doivent être séparées autant que possible. Les schémas détaillés seront définis avant l'implémentation.

## 7. API indicative

Exemples de routes à concevoir, non encore implémentées :

| Méthode | Route indicative | Usage |
|---|---|---|
| POST | /api/v1/audio | Déposer un fichier audio. |
| POST | /api/v1/transcriptions | Créer une tâche ASR. |
| GET | /api/v1/jobs/{id} | Consulter le statut d'une tâche. |
| GET | /api/v1/transcriptions/{id} | Consulter une transcription autorisée. |
| PATCH | /api/v1/transcriptions/{id} | Enregistrer une correction. |
| POST | /api/v1/translations | Créer une tâche de traduction. |
| POST | /api/v1/speech | Créer une tâche TTS. |
| GET | /api/v1/languages | Lister les langues et fonctions activées. |
| GET | /api/v1/models | Lister les modèles et leurs statuts publics. |

Les routes définitives devront utiliser une validation stricte, une authentification adaptée et une documentation OpenAPI.

## 8. Sécurité technique

- HTTPS obligatoire en production.
- Secrets gérés par variables sécurisées ou gestionnaire de secrets.
- Aucun token, mot de passe ou clé privée dans Git.
- Contrôle d'accès à chaque ressource.
- Limitation de débit et quotas adaptés.
- Validation du type réel des fichiers et protection contre les fichiers malveillants.
- Journaux expurgés des contenus audio et textes sensibles.
- Sauvegardes chiffrées et tests de restauration.
- Mises à jour des dépendances et analyse de vulnérabilités.

## 9. Déploiement progressif

**Développement local :** Docker Compose, données fictives ou autorisées, modèles de test.

**Pilote privé :** serveur contrôlé, comptes limités, jeux d'évaluation autorisés, surveillance renforcée.

**Service public :** uniquement après audit sécurité, validation juridique, tests de charge, politique de conservation et procédure d'incident.

Kubernetes n'est pas nécessaire au démarrage ; il sera étudié seulement si la charge et l'exploitation le justifient.

## 10. Décisions techniques ouvertes

- Hébergement local, cloud ou hybride.
- Ressources CPU/GPU disponibles et coûts.
- Fournisseur de stockage et sauvegarde.
- Modèles exacts par langue et tâche.
- Authentification et gestion des comptes.
- Politique de rétention des fichiers.
- Choix final de la file de tâches.
- Stratégie d'observabilité et de supervision.

## 11. Critères de validation de l'architecture

Un prototype devra démontrer : installation reproductible, création et suivi d'une tâche, stockage privé, contrôle des droits, traitement d'un audio autorisé, traçabilité du modèle, gestion d'erreur, tests automatisés et suppression conforme aux règles retenues.
