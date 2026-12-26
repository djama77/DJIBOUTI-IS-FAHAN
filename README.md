# DJIBOUTI IS FAHAN
### Les langues de Djibouti à l'ère de l'intelligence artificielle

![Statut](https://img.shields.io/badge/statut-MVP%20technique%20v0.2-orange)
![Licence](https://img.shields.io/badge/licence-%C3%A0%20d%C3%A9finir-lightgrey)
![Langues](https://img.shields.io/badge/langues-4-orange)

**DJIBOUTI IS FAHAN** est un projet open source visant à concevoir une plateforme d'intelligence artificielle vocale et linguistique adaptée à Djibouti et à la Corne de l'Afrique. Le projet ambitionne de faciliter la reconnaissance vocale, la transcription, la traduction et, lorsque les données et les évaluations le permettent, la synthèse vocale dans quatre langues :

- Français
- Somali
- Arabe
- Afar

**État du projet :** MVP technique v0.2. L'interface web, l'API, les tests API et un adaptateur optionnel faster-whisper sont intégrés. La transcription réelle nécessite l'installation du moteur et le téléchargement d'un modèle ; la qualité linguistique n'est pas encore validée. La traduction et la synthèse vocale ne sont pas encore implémentées. La licence Apache-2.0 reste une proposition à confirmer.

Le projet privilégie une approche progressive, mesurable, respectueuse des communautés linguistiques et fondée sur des données dont l'origine, les conditions d'utilisation et le consentement sont documentés.

> **Vision :** construire des outils numériques ouverts qui rendent les technologies vocales et linguistiques plus accessibles aux locuteurs des langues de Djibouti.

---

## Sommaire

1. [Présentation du projet](#1-présentation-du-projet)
2. [Contexte et justification](#2-contexte-et-justification)
3. [Objectifs](#3-objectifs)
4. [Périmètre linguistique](#4-périmètre-linguistique)
5. [Utilisateurs et cas d'usage](#5-utilisateurs-et-cas-dusage)
6. [Fonctionnalités attendues](#6-fonctionnalités-attendues)
7. [Exigences fonctionnelles](#7-exigences-fonctionnelles)
8. [Architecture technique cible](#8-architecture-technique-cible)
9. [Données et corpus linguistiques](#9-données-et-corpus-linguistiques)
10. [Modèles IA et projets open source à étudier](#10-modèles-ia-et-projets-open-source-à-étudier)
11. [Évaluation et assurance qualité](#11-évaluation-et-assurance-qualité)
12. [Sécurité, confidentialité et éthique](#12-sécurité-confidentialité-et-éthique)
13. [Périmètre du MVP](#13-périmètre-du-mvp)
14. [Feuille de route indicative](#14-feuille-de-route-indicative)
15. [Organisation de l'équipe](#15-organisation-de-léquipe)
16. [Structure proposée du dépôt](#16-structure-proposée-du-dépôt)
17. [Licence et gouvernance open source](#17-licence-et-gouvernance-open-source)
18. [Risques et mesures de maîtrise](#18-risques-et-mesures-de-maîtrise)
19. [Indicateurs de réussite](#19-indicateurs-de-réussite)
20. [Contribution et prochaines étapes](#20-contribution-et-prochaines-étapes)

### Documents détaillés

- [Cahier des charges fonctionnel](docs/cahier-des-charges-fonctionnel.md)
- [Architecture technique cible](docs/architecture-technique.md)
- [Données, collecte et consentement](docs/donnees-et-consentement.md)
- [Protocole d'évaluation linguistique](docs/evaluation-linguistique.md)
- [Feuille de route](docs/feuille-de-route.md)
- [Inventaire des modèles, corpus et licences](docs/inventaire-modeles-et-corpus.md)
- [Prototype MVP v0.2 : installation, ASR et tests](docs/prototype-mvp-v0.2.md)

---

## Prototype technique initial (v0.1)

Le dépôt contient désormais une première interface web dans `frontend/` et une API FastAPI dans `backend/`. Cette version permet de sélectionner l'une des quatre langues, de préparer l'envoi d'un fichier audio et de vérifier les premiers endpoints de l'API. Le moteur ASR n'est volontairement pas encore connecté : l'API renvoie un statut explicite plutôt que de fabriquer une transcription. Les étapes de lancement et les limites sont décrites dans [le guide du prototype](docs/prototype-mvp-v0.2.md).

## 1. Présentation du projet

DJIBOUTI IS FAHAN est une plateforme logicielle modulaire qui doit permettre à un utilisateur de travailler avec la parole et le texte dans les langues ciblées. Elle ne doit pas être conçue comme un modèle unique supposé maîtriser parfaitement les quatre langues dès son lancement. Il s'agit plutôt d'un environnement intégrant plusieurs modèles, outils, corpus et services, dont les performances seront évaluées séparément.

Les quatre fonctions technologiques principales sont :

- **ASR — Automatic Speech Recognition :** transformer la parole en texte.
- **MT — Machine Translation :** traduire un texte d'une langue vers une autre.
- **TTS — Text-to-Speech :** produire une voix artificielle à partir d'un texte.
- **Outils de corpus :** collecter, organiser, annoter, corriger et documenter des données linguistiques.

À terme, la plateforme pourra proposer des parcours vocaux combinant ces fonctions, par exemple écouter une phrase en somali, la transcrire, la traduire en français puis lire la traduction à voix haute. Chaque étape devra indiquer son niveau de fiabilité.

## 2. Contexte et justification

Les technologies de reconnaissance et de synthèse vocales sont inégalement développées selon les langues. Les langues disposant de grands corpus numériques bénéficient généralement de modèles plus avancés que les langues moins dotées en données.

À Djibouti et dans la région, les besoins de communication multilingue concernent notamment les services publics, l'éducation, la formation, les enquêtes, l'information, l'accompagnement communautaire et les activités humanitaires.

Le projet vise à contribuer à la réduction de cette fracture numérique linguistique. Il devra notamment :

- soutenir la production de ressources linguistiques documentées ;
- tester et adapter des modèles existants lorsque leurs licences le permettent ;
- faciliter la correction humaine des transcriptions et traductions ;
- publier des outils réutilisables par les développeurs, chercheurs et organisations ;
- éviter de présenter comme fiables des résultats qui n'ont pas été évalués.

## 3. Objectifs

### 3.1 Objectif général

Concevoir et développer une plateforme open source de technologies vocales et linguistiques pour le français, le somali, l'arabe et l'afar, en accordant une attention particulière aux besoins des utilisateurs de Djibouti et de la Corne de l'Afrique.

### 3.2 Objectifs spécifiques

1. Mettre à disposition un service de transcription audio.
2. Proposer des outils de traduction entre les langues prises en charge.
3. Intégrer la synthèse vocale pour les langues et les voix dont la qualité est suffisante.
4. Constituer progressivement des corpus audio et textuels documentés.
5. Mettre en place une interface de correction et de validation humaine.
6. Mesurer les performances par langue, accent, domaine et direction de traduction.
7. Fournir une API et une documentation permettant la réutilisation des services.
8. Développer une communauté de contributeurs linguistiques et techniques.

## 4. Périmètre linguistique

| Langue | Éléments à prendre en compte |
|---|---|
| Français | Variétés de prononciation, vocabulaire administratif et courant, qualité de transcription. |
| Somali | Variantes de prononciation, noms propres, vocabulaire local et qualité des corpus disponibles. |
| Arabe | Distinguer l'arabe standard moderne des variétés parlées ; gérer l'écriture de droite à gauche. |
| Afar | Documenter les variantes, les conventions orthographiques et les ressources disponibles avec l'aide de locuteurs compétents. |

Quatre langues représentent théoriquement douze directions de traduction (A vers B et B vers A). Il ne faut toutefois pas supposer que chacune sera disponible avec la même qualité. Les directions seront activées progressivement après évaluation.

### Principes linguistiques

- Faire participer des locuteurs et relecteurs compétents.
- Documenter les conventions d'écriture retenues.
- Préserver les caractères, signes diacritiques et noms propres.
- Gérer correctement l'affichage RTL pour l'arabe.
- Distinguer les résultats expérimentaux des résultats validés.
- Ne pas réduire une langue à une seule prononciation ou à un seul accent.

## 5. Utilisateurs et cas d'usage

Les publics visés comprennent :

- citoyens et usagers de services multilingues ;
- enseignants, apprenants et formateurs ;
- administrations et organismes publics ;
- chercheurs et équipes de traitement automatique des langues ;
- médias et producteurs de contenus ;
- associations et organisations humanitaires ;
- développeurs souhaitant intégrer une API vocale.

### Exemples de cas d'usage

1. Transcrire un enregistrement audio en français, somali, arabe ou afar.
2. Traduire un texte court entre deux langues prises en charge.
3. Lire à voix haute un texte dans une voix disponible et évaluée.
4. Corriger une transcription automatiquement générée.
5. Préparer des supports d'information multilingues.
6. Faciliter la collecte de données d'enquête, sous réserve de consentement et de règles strictes de confidentialité.
7. Constituer des corpus communautaires pour améliorer progressivement les modèles.

La plateforme ne doit pas remplacer un interprète qualifié dans les situations médicales, judiciaires ou administratives à forts enjeux. Dans ces contextes, ses résultats ne peuvent être qu'une aide clairement signalée et soumise à validation humaine.

## 6. Fonctionnalités attendues

### 6.1 Gestion des comptes et des rôles

- Accès public aux fonctions autorisées.
- Comptes contributeurs pour les annotations.
- Comptes administrateurs pour la gestion des corpus et des utilisateurs.
- Rôles et permissions définis selon le principe du moindre privilège.

### 6.2 Reconnaissance vocale et transcription

- Importer un fichier audio.
- Enregistrer un extrait depuis le navigateur ou le téléphone.
- Sélectionner la langue lorsque celle-ci est connue.
- Proposer une détection automatique uniquement si elle est suffisamment fiable.
- Générer une transcription.
- Afficher les segments et horodatages lorsqu'ils sont disponibles.
- Permettre la correction manuelle.
- Exporter le texte et les métadonnées autorisées.

### 6.3 Traduction

- Saisir ou coller un texte.
- Choisir la langue source et la langue cible.
- Obtenir une traduction avec indication de son statut de validation.
- Copier ou télécharger le résultat.
- Signaler une traduction incorrecte et proposer une correction.
- Conserver, lorsque cela est autorisé, l'historique des corrections pour l'amélioration du système.

### 6.4 Synthèse vocale

- Saisir un texte.
- Choisir une langue et une voix disponible.
- Générer un fichier audio.
- Écouter et télécharger le résultat.
- Afficher clairement les langues et voix non encore prises en charge.

Aucune voix ne doit être clonée à partir d'un enregistrement sans autorisation explicite, spécifique et documentée de la personne concernée.

### 6.5 Atelier de validation linguistique

- Afficher l'audio et la transcription associée.
- Permettre à un relecteur autorisé de corriger le texte.
- Enregistrer le statut de validation.
- Conserver une trace des modifications.
- Prévoir une procédure de signalement et de résolution des désaccords.

### 6.6 Administration et suivi

- Gérer les utilisateurs et leurs rôles.
- Gérer les langues, corpus et jeux de données.
- Suivre les volumes de traitement et les erreurs.
- Consulter les résultats des évaluations.
- Désactiver un modèle ou une fonction dont la qualité ou la sécurité est insuffisante.

## 7. Exigences fonctionnelles

| Référence | Exigence | Priorité |
|---|---|---|
| F-01 | L'utilisateur peut importer un fichier audio accepté. | MVP |
| F-02 | L'utilisateur peut sélectionner une langue de transcription. | MVP |
| F-03 | Le système retourne une transcription et un statut de traitement. | MVP |
| F-04 | L'utilisateur peut corriger une transcription. | MVP |
| F-05 | L'utilisateur peut demander une traduction pour une direction activée. | MVP |
| F-06 | Le système indique si le résultat est expérimental ou évalué. | MVP |
| F-07 | L'utilisateur peut exporter un résultat autorisé. | MVP |
| F-08 | Un administrateur peut gérer les utilisateurs et les corpus. | MVP |
| F-09 | Un relecteur peut valider ou rejeter une annotation. | Version suivante |
| F-10 | Une voix TTS peut être sélectionnée pour les langues validées. | Version suivante |
| F-11 | L'application peut traiter des échanges vocaux en quasi-temps réel. | Version ultérieure |
| F-12 | Une application mobile peut fonctionner avec des capacités hors ligne limitées. | Version ultérieure |

### Exigences non fonctionnelles

- Interface responsive et accessible.
- API documentée et versionnée.
- Architecture modulaire.
- Journalisation sans exposition inutile de données personnelles.
- Contrôles d'accès et chiffrement des échanges.
- Tests automatisés.
- Sauvegardes et procédure de restauration.
- Surveillance des erreurs et des performances.
- Compatibilité avec un déploiement local ou sur serveur cloud.
- Documentation d'installation et d'exploitation.

## 8. Architecture technique cible

L'architecture proposée est indicative. Les choix définitifs seront confirmés par un prototype et une étude des ressources disponibles.

| Couche | Technologies candidates | Rôle |
|---|---|---|
| Interface web | React / Next.js | Interface utilisateur et administration. |
| Application mobile | Flutter | Collecte audio et usage mobile ultérieur. |
| API | Python / FastAPI | Exposer les fonctions et gérer les requêtes. |
| IA et NLP | PyTorch, Transformers | Intégrer et servir les modèles. |
| Base de données | PostgreSQL | Comptes, tâches, métadonnées et validations. |
| Stockage audio | MinIO ou stockage objet compatible S3 | Stockage contrôlé des fichiers. |
| Traitements asynchrones | Redis et Celery | Files de traitement audio et tâches longues. |
| Déploiement | Docker | Reproductibilité et déploiement. |
| Tests | Pytest | Tests unitaires et d'intégration. |

### Schéma logique

```text
Utilisateur (Web / Mobile)
          |
          v
      API FastAPI
          |
   +------+-------------------+
   |          |               |
   v          v               v
  ASR         MT              TTS
   |          |               |
   +----------+---------------+
              |
       PostgreSQL
              |
       Stockage audio
              |
   Atelier de validation humaine
              |
      Corpus documentés
```

Les services ASR, MT et TTS devront être indépendants afin de pouvoir remplacer un modèle sans reconstruire toute la plateforme.

## 9. Données et corpus linguistiques

La qualité du projet dépendra fortement de la qualité, de la diversité et des droits d'utilisation des données.

### 9.1 Types de données

- Enregistrements audio consentis.
- Transcriptions vérifiées.
- Textes parallèles pour la traduction.
- Textes validés pour la synthèse vocale.
- Métadonnées techniques et linguistiques non excessives.
- Annotations et historiques de correction.

### 9.2 Métadonnées minimales recommandées

Chaque élément de corpus devra être associé, selon le besoin et les autorisations, à :

- un identifiant technique non nominatif ;
- la langue et, si pertinent, la variante déclarée ;
- le type de contenu ;
- le format et la durée de l'audio ;
- la méthode de collecte ;
- la date de collecte ou de traitement ;
- le statut de consentement et les droits associés ;
- le statut de transcription ou de validation ;
- la version du jeu de données.

Les informations identifiantes ne doivent pas être intégrées aux corpus publics. Les fichiers sensibles doivent être séparés des données de recherche et protégés par des contrôles d'accès.

### 9.3 Constitution des corpus

1. Définir un protocole de collecte.
2. Informer les participants et recueillir leur consentement.
3. Vérifier les droits d'utilisation.
4. Enregistrer dans des conditions documentées.
5. Contrôler la qualité sonore.
6. Transcrire et faire relire.
7. Détecter les doublons et erreurs.
8. Versionner les données et publier uniquement les éléments autorisés.

Aucun corpus ne sera publié automatiquement du seul fait qu'il a été collecté. La licence, le consentement et les risques de réidentification doivent être examinés au préalable.

## 10. Modèles IA et projets open source à étudier

Les projets ci-dessous constituent des pistes d'étude et non des dépendances déjà validées. Avant toute intégration, il faudra vérifier la licence du code, celle des poids du modèle, celle des données d'entraînement et les restrictions d'usage commercial.

| Projet / ressource | Apport potentiel | Vérifications nécessaires |
|---|---|---|
| [Mozilla Common Voice](https://commonvoice.mozilla.org/) | Corpus vocal communautaire et méthodes de collecte. | Disponibilité et licence par version et langue. |
| [Masakhane MT](https://github.com/masakhane-io/masakhane-mt) | Recherche et communauté autour de la traduction automatique africaine. | Langues, modèles et licences disponibles. |
| [AfriSpeech](https://github.com/AfriSpeech) | Outils et ressources pour la parole en langues africaines. | Licence de chaque dépôt, corpus et modèle. |
| [Africa-Whisper](https://github.com/AfriSpeech/africa-whisper) | Piste pour la reconnaissance vocale multilingue africaine. | Performances réelles sur les quatre langues ciblées. |
| [VoiceLink Core](https://github.com/Neuravox-Foundation/voicelink-core) | Pipeline de traitement et de préparation de données vocales. | Compatibilité, maintenance et licences. |
| [AfricanVoices](https://github.com/neulab/africanvoices) | Ressources de recherche en synthèse vocale africaine. | Couverture linguistique et droits des voix. |
| [Recherche GitHub « Ogaal ASR »](https://github.com/search?q=Ogaal+ASR&type=repositories) | Piste de recherche pour la reconnaissance vocale en somali. | Retrouver et vérifier le dépôt exact, le modèle et sa licence avant adoption. |
| [Hugging Face](https://huggingface.co/) | Hébergement et découverte de modèles et corpus. | Examiner chaque fiche de modèle et chaque licence. |

**Règle de sélection :** aucun modèle ne sera intégré en production uniquement sur la base de sa popularité ou d'une annonce de couverture linguistique. Il devra passer des tests sur des données représentatives, indépendantes et autorisées.

## 11. Évaluation et assurance qualité

Les performances seront évaluées séparément pour chaque langue et chaque tâche.

### Reconnaissance vocale

- **WER (Word Error Rate)** : taux d'erreur au niveau des mots.
- **CER (Character Error Rate)** : taux d'erreur au niveau des caractères.
- Taux de transcription exploitable.
- Performance selon le bruit, la durée et les conditions d'enregistrement.

### Traduction automatique

- Évaluation automatique avec des métriques adaptées, par exemple chrF ou BLEU lorsque leur usage est pertinent.
- Évaluation humaine par des locuteurs compétents.
- Exactitude du sens, fluidité, terminologie et traitement des noms propres.
- Analyse par direction de traduction.

### Synthèse vocale

- Intelligibilité.
- Naturel de la voix.
- Prononciation et prosodie.
- Évaluation humaine par langue.

### Protocole qualité

- Constituer un jeu de test distinct des données d'entraînement.
- Documenter les caractéristiques du jeu de test.
- Publier les résultats et les limites.
- Répéter les évaluations à chaque changement important de modèle.
- Ne pas afficher un score global qui masquerait les écarts entre langues.

## 12. Sécurité, confidentialité et éthique

Le projet adoptera les principes suivants :

1. Consentement explicite et compréhensible pour toute collecte de voix.
2. Finalité clairement annoncée et limitée.
3. Possibilité de retrait du consentement et procédure de suppression lorsque cela est applicable.
4. Minimisation des données personnelles.
5. Durées de conservation définies.
6. Accès limité aux fichiers audio sensibles.
7. Chiffrement des échanges et protection des secrets techniques.
8. Traçabilité des accès administratifs.
9. Interdiction de cloner une voix sans autorisation spécifique.
10. Signalement clair des contenus générés par IA.
11. Relecture humaine pour les usages à forts enjeux.
12. Analyse des biais et des écarts de performance entre groupes et variantes linguistiques.

Les exigences juridiques applicables devront être examinées avant toute collecte ou mise à disposition publique de données.

## 13. Périmètre du MVP

Le MVP (produit minimum viable) doit démontrer une chaîne fonctionnelle simple sans promettre une couverture parfaite des quatre langues.

### Inclus dans le MVP

- Interface web responsive.
- Sélection de la langue.
- Import d'un fichier audio.
- Transcription avec un modèle disponible et testé.
- Correction manuelle de la transcription.
- Traduction pour les directions effectivement évaluées.
- Affichage du statut expérimental ou validé.
- Export des résultats.
- Administration minimale.
- Documentation technique et protocole de test.

### À reporter après le MVP

- Conversation vocale en temps réel.
- Assistant conversationnel généraliste.
- Clonage de voix.
- Application mobile complète hors ligne.
- Déploiement à grande échelle.
- Promesse de qualité identique pour toutes les langues et toutes les directions.

### Critères d'acceptation du MVP

- Installation reproductible à partir de la documentation.
- Parcours audio-transcription opérationnel.
- Possibilité de corriger et d'exporter un résultat.
- Journalisation des erreurs.
- Tests automatisés essentiels.
- Résultats d'évaluation documentés pour chaque langue activée.
- Gestion du consentement et des accès aux données de test.

## 14. Feuille de route indicative

| Phase | Période indicative | Livrables |
|---|---:|---|
| 0. Cadrage | Semaines 1–2 | Besoins, gouvernance, choix techniques, inventaire des données. |
| 1. Prototype | Semaines 3–4 | API de test, interface simple, premier pipeline audio. |
| 2. MVP ASR | Semaines 5–7 | Import audio, transcription, correction, tests initiaux. |
| 3. Traduction | Semaines 8–9 | Intégration de directions de traduction évaluées. |
| 4. Administration et qualité | Semaines 10–11 | Gestion des corpus, rôles, tableaux de suivi et rapports. |
| 5. Préparation pilote | Semaines 12–13 | Documentation, audit, retours utilisateurs et version pilote. |

Ce calendrier est une hypothèse de planification. Il dépend de la disponibilité des modèles, des corpus, des compétences et des ressources de calcul. La synthèse vocale et les fonctions temps réel pourront faire l'objet d'une phase ultérieure.

## 15. Organisation de l'équipe

Une équipe minimale pourrait réunir :

- un responsable produit / coordination ;
- un ingénieur IA / NLP ;
- un développeur backend ;
- un développeur frontend ;
- un spécialiste données et infrastructure ;
- des locuteurs-relecteurs pour les quatre langues ;
- un référent protection des données et éthique, selon les besoins.

Les rôles peuvent être cumulés au démarrage, mais la validation linguistique doit rester indépendante du seul développement technique.

## 16. Structure proposée du dépôt

```text
DJIBOUTI-IS-FAHAN/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
├── .gitignore
├── docs/
│   ├── cahier-des-charges/
│   ├── architecture/
│   ├── langues/
│   ├── collecte-donnees/
│   ├── evaluation/
│   └── decisions-techniques/
├── frontend/
├── mobile/
├── backend/
│   ├── api/
│   ├── auth/
│   └── services/
├── ai/
│   ├── asr/
│   ├── translation/
│   ├── tts/
│   └── evaluation/
├── datasets/
│   ├── documentation/
│   └── sample-manifests/
├── tests/
├── scripts/
└── deployment/
    ├── docker/
    └── monitoring/
```

Les fichiers audio privés, les secrets, les clés API et les corpus soumis à restriction ne doivent jamais être ajoutés au dépôt Git public. Les répertoires de données ne contiendront que des exemples non sensibles, des manifestes et de la documentation autorisés.

## 17. Licence et gouvernance open source

La licence proposée pour le code du projet est **Apache License 2.0**, sous réserve de validation avant publication du fichier LICENSE. Elle permet une réutilisation large du code tout en prévoyant des dispositions relatives aux contributions et aux brevets.

Attention : la licence du dépôt ne s'applique pas automatiquement aux modèles, aux poids, aux corpus, aux enregistrements vocaux ou aux ressources tierces. Chaque composant doit conserver ses propres conditions d'utilisation.

### Principes de gouvernance

- Développement public et traçable.
- Contributions par pull requests.
- Revue de code avant fusion.
- Tests automatisés.
- Documentation des décisions techniques.
- Déclaration des dépendances et de leurs licences.
- Processus de signalement des vulnérabilités.
- Respect des communautés linguistiques et des contributeurs.

## 18. Risques et mesures de maîtrise

| Risque | Mesure de maîtrise |
|---|---|
| Peu de données en afar ou somali | Collecte progressive, partenariats, validation communautaire et transparence sur les limites. |
| Qualité inégale des modèles | Évaluation séparée par langue et activation progressive. |
| Restrictions de licence | Audit des licences du code, des modèles et des corpus avant intégration. |
| Bruit et mauvaise qualité audio | Guide d'enregistrement, contrôle qualité et tests en conditions réelles. |
| Erreurs de traduction à forts enjeux | Avertissements et validation humaine obligatoire dans les contextes sensibles. |
| Atteinte à la vie privée | Consentement, minimisation, contrôle d'accès et conservation limitée. |
| Coût de calcul élevé | Modèles légers, traitement asynchrone et mesure des coûts. |
| Dépendance à un fournisseur | Architecture modulaire et possibilité d'héberger les composants compatibles. |
| Faible participation communautaire | Documentation accessible, reconnaissance des contributions et gouvernance inclusive. |

## 19. Indicateurs de réussite

Les indicateurs seront établis après la mesure de référence. Les objectifs chiffrés ne doivent pas être inventés avant les premiers tests.

| Domaine | Indicateur |
|---|---|
| Couverture linguistique | Nombre de langues disposant d'un pipeline évalué. |
| Reconnaissance vocale | WER et CER par langue et conditions d'enregistrement. |
| Traduction | Résultats automatiques et évaluations humaines par direction. |
| Synthèse vocale | Nombre de langues/voix évaluées et scores d'intelligibilité. |
| Données | Heures audio autorisées, transcrites et validées par langue. |
| Qualité | Taux de corrections, erreurs bloquantes et régressions. |
| Usage | Utilisateurs actifs, traitements réalisés et taux de réussite des tâches. |
| Communauté | Contributeurs, relecteurs et pull requests acceptées. |
| Fiabilité | Disponibilité du service, temps de réponse et taux d'échec. |
| Gouvernance | Part des jeux de données avec provenance, consentement et licence documentés. |

## 20. Contribution et prochaines étapes

Le projet est en phase de cadrage et de préparation. Les contributions utiles pourront concerner le code, la documentation, les tests, les ressources linguistiques et la validation communautaire.

### Première liste de travail

- [ ] Valider le périmètre fonctionnel du MVP.
- [ ] Définir les conventions orthographiques et les variantes à documenter.
- [ ] Faire l'inventaire des modèles ASR, MT et TTS pour chaque langue.
- [ ] Vérifier les licences des modèles et des corpus pressentis.
- [ ] Définir le protocole de consentement et de collecte.
- [ ] Constituer un petit jeu de test représentatif et autorisé.
- [ ] Réaliser un prototype de transcription.
- [ ] Mettre en place l'API et les tests automatisés.
- [ ] Concevoir l'interface de correction.
- [ ] Publier les premiers résultats d'évaluation.

### Comment contribuer

1. Ouvrir une issue pour décrire un besoin, une anomalie ou une proposition.
2. Consulter les documents du répertoire `docs/`.
3. Proposer une modification dans une branche dédiée.
4. Ajouter des tests et mettre à jour la documentation.
5. Soumettre une pull request pour revue.

Les contributions de corpus doivent impérativement inclure les informations de provenance, de consentement et de licence requises. Ne publiez aucun enregistrement personnel ou sensible sans autorisation valable.

---

## Conclusion

DJIBOUTI IS FAHAN ambitionne de devenir une infrastructure ouverte, évolutive et utile pour les technologies vocales et linguistiques à Djibouti et dans la Corne de l'Afrique. Sa crédibilité reposera moins sur le nombre de fonctionnalités annoncées que sur la qualité mesurée des résultats, la transparence des limites, la protection des locuteurs et la participation des communautés concernées.

Le développement doit avancer par étapes : documenter les ressources, tester les modèles, construire un MVP, évaluer les performances, puis élargir progressivement les fonctions et les langues.

**Les langues de Djibouti, à l'ère de l'intelligence artificielle.**
