# Inventaire des modèles, corpus et projets open source

**Version :** 1.0 — inventaire documentaire initial  
**Date de consultation :** 26 décembre 2026  
**Statut :** recherche préliminaire ; aucune brique n'est encore intégrée ou validée dans DJIBOUTI IS FAHAN.

> Important : les performances citées ci-dessous sont celles publiées par les équipes des projets consultés. Elles ne constituent pas une validation indépendante, ni une garantie de qualité sur les accents, usages et enregistrements de Djibouti.

## 1. Synthèse exécutive

La recherche confirme qu'il existe des ressources concrètes pour les quatre langues, mais elles ne couvrent pas uniformément les mêmes fonctions.

- **Somali ASR :** Ogaal ASR est une piste spécialisée et directement exploitable pour un prototype.
- **Afar ASR :** le modèle EthioSpeech w2v2-BERT v5 constitue une piste importante. Il annonce une couverture afar et somali, mais sa licence doit être clarifiée avant toute intégration.
- **Français et arabe ASR :** Whisper Large-v3 est un candidat de référence à tester.
- **Afar et Somali MT :** HornMT fournit un corpus parallèle de référence incluant les deux langues et l'anglais ; il s'agit d'un jeu de données/benchmark, pas d'un moteur de traduction.
- **Afar et Somali TTS :** un checkpoint VoxCPM entraîné sur AfriSpeech annonce la prise en charge de ces langues. Sa provenance, les licences des données et la licence effective du checkpoint doivent être contrôlées.
- **Arabe et français TTS :** NVIDIA MagpieTTS Multilingual annonce les deux langues, avec une licence NVIDIA Open Model License à examiner.
- **Données communautaires :** Common Voice reste une piste pour les langues effectivement disponibles dans chaque version. Depuis Common Voice 23.0, les téléchargements passent par Mozilla Data Collective ; les jeux de données de langues sont indiqués sous CC0.

## 2. Matrice de couverture initiale

| Langue | ASR — reconnaissance | MT — traduction | TTS — synthèse |
|---|---|---|---|
| Français | Whisper Large-v3 à tester | Corpus et modèles à inventorier ; directions à évaluer | MagpieTTS candidat ; évaluation nécessaire |
| Somali | Ogaal ASR ; EthioSpeech w2v2-BERT en comparaison | HornMT ; SomNLP-Translate comme piste de données | VoxCPM AfriSpeech candidat ; MMS-TTS-Som en alternative non commerciale |
| Arabe | Whisper Large-v3 à tester | Modèles et corpus à inventorier | MagpieTTS candidat ; évaluation nécessaire |
| Afar | EthioSpeech w2v2-BERT v5, licence à clarifier | HornMT | VoxCPM AfriSpeech candidat ; qualité et licence à vérifier |

Cette matrice indique des ressources identifiées, pas des fonctionnalités disponibles. Chaque case devra passer une évaluation locale.

## 3. Reconnaissance vocale (ASR)

### 3.1 Ogaal ASR — Somali

- Dépôt : https://github.com/Ogaal-Labs/Ogaal-ASR
- Modèle : https://huggingface.co/Ogaal-Labs/Ogaal-ASR
- Base : Whisper Large-v3 affiné pour le somali.
- Données d'entraînement annoncées : environ 72,1 heures.
- Résultats publiés par l'équipe : WER test 0,2278 ; CER test 0,1186.
- Licence indiquée pour le dépôt et le modèle : Apache-2.0.
- Limite : modèle spécialisé somali ; la performance varie selon les accents, le bruit, les microphones et les domaines.

**Avis :** premier candidat à intégrer dans un banc d'essai somali, sans le déclarer validé avant une comparaison indépendante.

### 3.2 EthioSpeech w2v2-BERT v5 — Afar et Somali

- Modèle : https://huggingface.co/ethiospeech01/w2v2-bert-ethio-v5
- Base : facebook/w2v-bert-2.0, environ 606 millions de paramètres.
- Langues annoncées : amharique, tigrinya, oromo, sidama, somali et afar.
- Résultats publiés sur le jeu de test EthioSpeech : WER 43,8 % pour l'afar et 24,1 % pour le somali.
- Le modèle publie également des résultats pour les autres langues couvertes.
- **Licence : non clairement indiquée dans la fiche consultée.**

**Avis :** piste de recherche prioritaire pour l'afar. Ne pas redistribuer, intégrer dans un produit ou utiliser en production avant d'obtenir et de vérifier une licence explicite. Les résultats restent ceux du jeu de test du projet, et non ceux d'un test indépendant à Djibouti.

### 3.3 Whisper Large-v3 — Français et Arabe

- Modèle officiel : https://huggingface.co/openai/whisper-large-v3
- Licence indiquée : Apache-2.0.
- Le modèle est présenté comme multilingue et couvre 99 langues.
- Il fournit une base comparative pertinente pour le français et l'arabe, et pourra également servir de baseline sur le somali si utile.

**Avis :** candidat commun de référence pour le prototype français/arabe. Tester les variantes d'arabe et les conditions audio locales ; ne pas supposer que le score global du modèle représente la qualité de chaque variété.

### 3.4 MMS ASR — candidat de comparaison, avec réserve de licence

- Modèle : https://huggingface.co/facebook/mms-1b-all
- Le modèle annonce une couverture de plus de 1 100 langues.
- Licence indiquée : CC-BY-NC-4.0, donc usage non commercial uniquement selon cette licence.
- Le modèle EthioSpeech compare également MMS sur son jeu de test ; dans cette comparaison, la ligne MMS ne fournit pas de résultat pour l'afar.

**Avis :** utile comme référence de recherche, mais pas comme dépendance par défaut d'un service commercial ou d'une API payante. Vérifier la présence exacte du code de langue et la qualité sur le corpus cible avant tout essai.

## 4. Traduction automatique (MT) et corpus parallèles

### 4.1 HornMT — benchmark pour les langues de la Corne de l'Afrique

- GitHub : https://github.com/asmelashteka/HornMT
- Présentation : https://lesan.ai/benchmark
- Zenodo : https://zenodo.org/records/6369442
- Langues : afar, amharique, anglais, oromo, somali et tigrinya.
- Contenu : extraits d'actualité alignés entre langues, avec métadonnées de source, date, catégorie et portée.
- Licence annoncée : Creative Commons Attribution 4.0 (CC BY 4.0).

**Utilité pour DJIBOUTI IS FAHAN :** construire un jeu de référence initial pour évaluer des traductions impliquant l'afar et le somali, en particulier via l'anglais. HornMT n'est pas un modèle de traduction prêt à servir des utilisateurs. Le corpus ne couvre pas directement le français ni l'arabe.

### 4.2 SomNLP-Translate — données anglais-somali

- GitHub : https://github.com/somastllc/SomNLP-Translate
- Objectif : pipeline reproductible de données parallèles anglais-somali, avec provenance, nettoyage, détection de langue, dédoublonnage et séparation des ensembles.
- Statut indiqué dans le README consulté : fondation M1 terminée ; les téléchargeurs et étapes de traitement suivants sont planifiés.

**Utilité :** suivre ce projet comme source de méthodes et de données futures. Ne pas considérer les étapes annoncées comme déjà livrées.

### 4.3 Somali Language Standard

- GitHub : https://github.com/somastllc/somali-language-standard
- Objectif : documenter orthographe, grammaire, terminologie, traduction, ressources et benchmarks somali.
- Le dépôt indique que ses standards sont encore en phase de proposition/revue et qu'aucun n'est déclaré stable dans le README consulté.

**Utilité :** source à suivre pour harmoniser les conventions d'écriture et la terminologie somalies. Ne pas la présenter comme une norme officielle stabilisée.

### 4.4 Stratégie MT recommandée

1. Commencer par constituer un benchmark de qualité pour les directions prioritaires.
2. Exploiter HornMT pour les paires et références où il est pertinent.
3. Étudier SomNLP-Translate pour les ressources anglais-somali.
4. Ajouter des textes français et arabes traduits et relus par des professionnels/locuteurs.
5. Évaluer les douze directions possibles séparément.
6. Ne déployer une direction qu'après évaluation humaine et automatique.

## 5. Synthèse vocale (TTS)

### 5.1 VoxCPM — AfriSpeech

- Fiche modèle consultée : https://huggingface.co/michsethowusu/voxcpm-afrispeech-full-inference-20260606
- Modèle de synthèse vocale basé sur VoxCPM, entraîné sur des sous-ensembles du corpus AfriSpeech.
- Langues annoncées : dont afar et somali, ainsi que plusieurs autres langues africaines.
- La fiche de ce checkpoint indique Apache-2.0.

**Réserve :** confirmer la provenance officielle du checkpoint, les conditions d'utilisation du modèle de base et les licences de chaque jeu de données d'entraînement. La présence d'une langue dans la fiche ne garantit pas une prononciation satisfaisante pour les variétés de Djibouti. Faire écouter les résultats à des locuteurs avant toute activation.

### 5.2 MMS-TTS-Som — Somali

- Modèle : https://huggingface.co/facebook/mms-tts-som
- Modèle TTS VITS spécialisé pour le somali.
- Licence indiquée : CC-BY-NC-4.0.

**Avis :** candidat de recherche non commercial uniquement sous la licence affichée. Ne pas l'utiliser dans un service commercial sans autre autorisation écrite applicable.

### 5.3 MagpieTTS Multilingual — Français et Arabe

- Modèle : https://huggingface.co/nvidia/magpie_tts_multilingual_357m
- Langues annoncées : arabe, français et dix autres langues.
- Licence : NVIDIA Open Model License.
- Le modèle annonce un usage commercial possible, sous réserve du respect de sa licence et de ses conditions.

**Avis :** candidat intéressant pour les prototypes français/arabe. Examiner les termes de licence, les exigences techniques et les voix disponibles avant de choisir cette dépendance.

## 6. Corpus audio et ressources communautaires

### Mozilla Common Voice

- Documentation : https://commonvoice.github.io/common-voice-docs/en/datasets/
- Depuis Common Voice 23.0, les jeux de données sont accessibles via Mozilla Data Collective.
- La documentation indique CC0 pour les jeux de données de langues.
- La disponibilité effective du français, de l'arabe et du somali doit être vérifiée pour la version téléchargée ; ne pas supposer que l'afar est disponible.

### AfriSpeech / africa-speech

- Ressource : https://huggingface.co/datasets/AfriSpeech/africa-speech
- Piste de corpus audio pour les langues africaines et pour l'entraînement/évaluation de modèles vocaux.
- Vérifier les conditions propres à chaque sous-ensemble, les autorisations de réutilisation et les métadonnées de consentement avant toute copie ou entraînement.

## 7. Tableau des licences et risques

| Ressource | Licence ou état constaté | Décision provisoire |
|---|---|---|
| Ogaal ASR | Apache-2.0 annoncée pour code et modèle | Candidat de test somali |
| Whisper Large-v3 | Apache-2.0 | Candidat de test français/arabe |
| EthioSpeech w2v2-BERT v5 | Licence non clairement affichée dans la fiche consultée | Bloqué pour intégration jusqu'à clarification |
| MMS ASR | CC-BY-NC-4.0 | Recherche non commerciale seulement |
| HornMT | CC BY 4.0 | Candidat pour benchmark MT, respecter attribution |
| SomNLP-Translate | Licence et statut des données à vérifier source par source | Suivi technique, pas de réutilisation automatique |
| Somali Language Standard | Code MIT et contenu CC BY 4.0 annoncés dans le dépôt | Ressource de normalisation à suivre ; standards non stabilisés |
| VoxCPM AfriSpeech checkpoint | Apache-2.0 affichée sur la fiche consultée | Candidat TTS ; vérifier les licences amont et le checkpoint officiel |
| MMS-TTS-Som | CC-BY-NC-4.0 | TTS somali non commercial seulement |
| MagpieTTS | NVIDIA Open Model License | Candidat français/arabe après revue des termes |
| Common Voice | CC0 selon la documentation actuelle | Candidat de corpus, disponibilité par langue à vérifier |

Une licence de code ne donne pas automatiquement les droits sur les poids, les corpus, les enregistrements ou les voix. Le registre des dépendances doit conserver les licences de chaque élément séparément.

## 8. Plan de test comparatif

Créer un jeu de test local, autorisé et tenu à l'écart de l'entraînement :

- Somali : comparer Ogaal ASR, EthioSpeech et Whisper si la configuration le permet.
- Afar : tester EthioSpeech et documenter les limites ; rechercher d'autres ressources et locuteurs validateurs.
- Français : comparer Whisper et MMS uniquement dans un contexte compatible avec la licence.
- Arabe : comparer Whisper, puis tester séparément arabe standard moderne et variétés parlées pertinentes.

Pour chaque test, enregistrer :
- identifiant pseudonyme de l'échantillon ;
- langue et variante déclarées ;
- durée et conditions audio ;
- modèle, version et paramètres ;
- transcription de référence validée ;
- WER/CER et erreurs qualitatives ;
- temps de traitement et matériel utilisé ;
- licence et provenance des données.

Pour le TTS, faire évaluer intelligibilité, prononciation, naturel et prosodie par des locuteurs compétents. Pour la traduction, faire évaluer fidélité, omissions, terminologie et fluidité.

## 9. Recommandation technique provisoire

### Première expérimentation
- ASR somali : Ogaal ASR.
- ASR afar : EthioSpeech w2v2-BERT v5, uniquement après clarification de licence.
- ASR français/arabe : Whisper Large-v3.
- MT : HornMT comme benchmark afar/somali/anglais ; compléter par un corpus français-arabe-somali-afar relu.
- TTS afar/somali : prototype VoxCPM AfriSpeech après audit des licences et tests locuteurs.
- TTS français/arabe : prototype MagpieTTS après revue de licence.

### Ce qui n'est pas décidé
Aucun de ces modèles n'est déclaré « modèle officiel » du projet. Aucune performance publiée n'est reprise comme objectif garanti. Le choix final dépendra des essais reproductibles, de la qualité sur les accents locaux, des ressources matérielles et des autorisations.

## 10. Actions à mener

- [ ] Vérifier et archiver les licences complètes de chaque modèle et corpus.
- [ ] Demander une clarification écrite sur la licence d'EthioSpeech w2v2-BERT v5.
- [ ] Confirmer l'origine officielle et les droits du checkpoint VoxCPM AfriSpeech.
- [ ] Vérifier les langues et versions disponibles dans Common Voice Data Collective.
- [ ] Définir les variétés d'arabe et les conventions de transcription somalies/afar.
- [ ] Constituer un petit jeu de test autorisé pour chaque langue.
- [ ] Recruter des locuteurs-relecteurs des quatre langues.
- [ ] Exécuter un benchmark comparatif reproductible.
- [ ] Publier les résultats et les limites dans le dépôt.
- [ ] Décider ensuite des dépendances à intégrer au MVP.

## 11. Sources principales consultées

- Ogaal ASR : https://github.com/Ogaal-Labs/Ogaal-ASR et https://huggingface.co/Ogaal-Labs/Ogaal-ASR
- EthioSpeech ASR : https://huggingface.co/ethiospeech01/w2v2-bert-ethio-v5
- Whisper Large-v3 : https://huggingface.co/openai/whisper-large-v3
- MMS ASR : https://huggingface.co/facebook/mms-1b-all
- HornMT : https://github.com/asmelashteka/HornMT et https://lesan.ai/benchmark
- SomNLP-Translate : https://github.com/somastllc/SomNLP-Translate
- Somali Language Standard : https://github.com/somastllc/somali-language-standard
- VoxCPM AfriSpeech : https://huggingface.co/michsethowusu/voxcpm-afrispeech-full-inference-20260606
- MMS-TTS-Som : https://huggingface.co/facebook/mms-tts-som
- MagpieTTS : https://huggingface.co/nvidia/magpie_tts_multilingual_357m
- Common Voice : https://commonvoice.github.io/common-voice-docs/en/datasets/
- AfriSpeech licensing and terms: https://www.afrispeech.org/licensing/ and https://afrispeech.org/terms/
