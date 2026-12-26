# Cahier des charges fonctionnel — DJIBOUTI IS FAHAN

**Version :** 1.0 — document de conception  
**Statut :** proposition à valider avec les utilisateurs, les locuteurs et l'équipe technique.

## 1. Objet du document

Ce document décrit les services attendus, les profils d'utilisateurs, les parcours fonctionnels et les critères d'acceptation de la plateforme DJIBOUTI IS FAHAN. Il complète le README principal. Il ne signifie pas que les fonctions sont déjà développées.

## 2. Périmètre linguistique

Langues cibles : français, somali, arabe et afar. Les langues et variantes effectivement activées dépendront de la disponibilité de ressources légalement utilisables et des résultats des évaluations. Pour l'arabe, l'arabe standard moderne et les variétés parlées doivent être distingués. Les conventions orthographiques du somali et de l'afar devront être documentées avec des locuteurs compétents.

Les quatre langues donnent douze directions théoriques de traduction. Chaque direction constitue une capacité distincte à tester et à activer séparément.

## 3. Profils et droits

| Profil | Droits attendus |
|---|---|
| Visiteur | Consulter la documentation et utiliser les fonctions publiques autorisées. |
| Utilisateur | Déposer un audio, demander une transcription ou une traduction, consulter et exporter ses résultats. |
| Annotateur | Corriger les transcriptions et annotations qui lui sont attribuées. |
| Validateur linguistique | Vérifier, accepter ou rejeter une annotation et documenter les désaccords. |
| Administrateur | Gérer les comptes, rôles, langues, modèles, corpus et paramètres. |
| Responsable de projet | Consulter les indicateurs, rapports de qualité et journaux autorisés. |

Les autorisations seront appliquées côté serveur. Un utilisateur ne doit jamais pouvoir accéder aux fichiers d'un autre utilisateur par simple modification d'un identifiant.

## 4. Modules fonctionnels

### 4.1 Comptes et authentification
- Inscription et connexion selon la politique retenue.
- Réinitialisation sécurisée du mot de passe.
- Gestion des rôles et révocation des sessions.
- Journalisation des opérations sensibles.
- Possibilité de désactiver ou supprimer un compte selon la politique de conservation.

### 4.2 Import et enregistrement audio
- Importer un fichier dans les formats explicitement acceptés par le système.
- Vérifier le type réel, la taille et la durée du fichier.
- Refuser les fichiers corrompus ou non pris en charge avec un message explicite.
- Enregistrer la langue déclarée, la date de traitement et les paramètres utiles.
- Informer l'utilisateur de la finalité du traitement et des règles de conservation.
- Ne pas rendre les fichiers accessibles publiquement par défaut.

### 4.3 Reconnaissance vocale (ASR)
- Permettre le choix de la langue ou de la variante lorsque disponible.
- Exécuter un modèle compatible avec le profil de traitement.
- Retourner le texte, le statut, la durée de traitement et les erreurs éventuelles.
- Conserver les horodatages et segments si le modèle les fournit.
- Afficher le modèle et sa version pour assurer la traçabilité.
- Signaler clairement les résultats expérimentaux.
- Permettre la correction manuelle et l'export autorisé.

### 4.4 Traduction automatique (MT)
- Choisir une langue source et une langue cible.
- Vérifier que la direction est activée.
- Produire la traduction avec le nom et la version du modèle.
- Préserver autant que possible les nombres, noms propres et éléments structurés.
- Afficher un avertissement lorsque la qualité n'est pas validée.
- Permettre le signalement et la correction par un relecteur autorisé.

### 4.5 Synthèse vocale (TTS)
- Accepter un texte et une langue prise en charge.
- Proposer uniquement les voix disponibles et autorisées.
- Générer un fichier audio téléchargeable.
- Informer sur les limites de prononciation et de qualité.
- Ne jamais proposer le clonage d'une voix sans consentement spécifique documenté.

### 4.6 Atelier de correction
- Présenter le texte, la langue, les segments et l'audio autorisé.
- Enregistrer les corrections avec auteur, date et version.
- Distinguer proposition, validation, rejet et arbitrage.
- Permettre le retour à une version précédente.
- Éviter qu'une correction non validée soit automatiquement considérée comme vérité de référence.

### 4.7 Administration
- Gérer les utilisateurs, rôles et langues activées.
- Enregistrer les modèles, versions, licences et fiches de modèle.
- Gérer les corpus et leurs autorisations.
- Consulter les erreurs techniques et indicateurs agrégés.
- Désactiver rapidement un modèle en cas de problème de qualité, de sécurité ou de licence.

## 5. Parcours utilisateurs prioritaires

### Parcours A — Transcrire un enregistrement
1. L'utilisateur ouvre l'espace de transcription.
2. Il choisit ou confirme la langue.
3. Il dépose un fichier audio.
4. Le système vérifie le fichier et affiche les conditions de traitement.
5. Le traitement est lancé.
6. L'utilisateur consulte le texte et son statut.
7. Il corrige si nécessaire.
8. Il exporte le résultat dans un format proposé.

### Parcours B — Traduire un texte
1. L'utilisateur saisit ou colle un texte.
2. Il choisit la langue source et la langue cible.
3. Le système vérifie la disponibilité de la direction.
4. La traduction est produite.
5. Le statut de qualité et les limites sont affichés.
6. L'utilisateur copie ou exporte le résultat.

### Parcours C — Valider une transcription
1. Un annotateur reçoit un élément assigné.
2. Il écoute l'audio auquel il a accès.
3. Il corrige le texte et signale les passages incertains.
4. Un validateur examine la proposition.
5. La version est acceptée, rejetée ou renvoyée pour correction.
6. L'historique est conservé.

## 6. Exigences fonctionnelles détaillées

| ID | Exigence | Critère d'acceptation |
|---|---|---|
| F-001 | Import audio | Un fichier valide est accepté ; un fichier invalide est refusé avec explication. |
| F-002 | Langue de traitement | La langue choisie est visible et enregistrée avec la tâche. |
| F-003 | Transcription | Le résultat est lié à une tâche, un modèle et une version. |
| F-004 | Statut | L'utilisateur distingue en attente, en cours, terminé et échoué. |
| F-005 | Correction | Une correction peut être enregistrée sans écraser l'historique. |
| F-006 | Traduction | Une direction non activée est refusée proprement. |
| F-007 | Export | Seuls les résultats autorisés par les droits de l'utilisateur sont exportables. |
| F-008 | Consentement | La finalité et les conditions applicables sont présentées avant collecte ou réutilisation. |
| F-009 | Administration | Les actions sensibles sont réservées aux rôles autorisés et journalisées. |
| F-010 | Évaluation | Les métriques sont publiées par langue, tâche et version de modèle. |

## 7. Exigences non fonctionnelles

- Sécurité : contrôle d'accès côté serveur, chiffrement en transit, gestion sûre des secrets.
- Confidentialité : collecte minimale, durée de conservation définie, suppression contrôlée.
- Disponibilité : erreurs explicites et reprise des tâches asynchrones.
- Performance : mesures de latence par type de tâche et taille de fichier.
- Accessibilité : interface utilisable au clavier et textes d'aide compréhensibles.
- Internationalisation : français, somali, arabe et afar ; prise en charge RTL pour l'arabe.
- Maintenabilité : modules indépendants, API versionnée, tests automatisés.
- Portabilité : environnement de développement reproductible et déploiement documenté.

## 8. Hors périmètre initial

Le MVP n'inclut pas la traduction certifiée, l'interprétation professionnelle, le clonage de voix, la conversation temps réel garantie, ni un fonctionnement hors ligne complet. Ces éléments exigent des études et validations supplémentaires.

## 9. Décisions restant à valider

- Formats et taille maximale des fichiers audio.
- Politique d'inscription et d'accès public.
- Hébergement et localisation des données.
- Durées de conservation par catégorie de données.
- Directions de traduction prioritaires.
- Seuils de qualité avant activation d'une fonction.
- Formats d'export et éventuelles limites d'utilisation.

## 10. Validation du document

Ce cahier des charges doit être revu par les responsables techniques, des représentants des locuteurs des quatre langues et un référent protection des données avant le lancement de la collecte réelle ou d'un pilote public.
