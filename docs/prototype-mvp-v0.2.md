# Prototype MVP — version 0.2

## Objectif

La version 0.2 fait évoluer le prototype initial avec un adaptateur optionnel
faster-whisper, un contrat commun pour les moteurs ASR et des tests automatisés
de l'API.

## État des fonctionnalités

| Fonction | État |
|---|---|
| Interface web responsive | Disponible |
| Sélection français / somali / arabe / afar | Disponible |
| API FastAPI et endpoint de santé | Disponible |
| Contrôle du format et de la taille audio | Disponible |
| Adaptateur faster-whisper | Intégré, optionnel, à installer/configurer |
| Transcription réelle | Possible après installation du moteur et téléchargement du modèle |
| Français / somali / arabe via le connecteur Whisper | Langues candidates, à évaluer sur des audios représentatifs |
| Afar | Nécessite un moteur séparé ; aucune transcription simulée |
| Tests automatisés API | Écrits, exécution locale encore à effectuer |
| Traduction automatique | Non implémentée |
| Synthèse vocale | Non implémentée |
| Authentification et stockage audio persistant | Non implémentés |

La disponibilité du connecteur ne constitue pas une validation de qualité
linguistique. Les résultats doivent être contrôlés avant tout usage important.

## Installation du backend

Depuis le répertoire `backend` :

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pip install -r requirements-asr.txt
```

Sous Windows PowerShell, activer l'environnement avec :

```powershell
.venv\\Scripts\\Activate.ps1
```

## Activer le moteur Whisper

Linux / macOS :

```bash
export ASR_PROVIDER=faster-whisper
export WHISPER_MODEL=small
export WHISPER_DEVICE=cpu
export WHISPER_COMPUTE_TYPE=int8
uvicorn app.main:app --reload
```

Windows PowerShell :

```powershell
$env:ASR_PROVIDER="faster-whisper"
$env:WHISPER_MODEL="small"
$env:WHISPER_DEVICE="cpu"
$env:WHISPER_COMPUTE_TYPE="int8"
uvicorn app.main:app --reload
```

Le modèle sera téléchargé par faster-whisper lors de son premier chargement.
Prévoir une connexion Internet à cette étape, ainsi que suffisamment d'espace
disque et de mémoire. Le modèle `small` est le choix initial prudent ; des
modèles plus grands peuvent être testés selon les ressources matérielles.

La documentation amont décrit l'installation par pip, les modes CPU INT8 et
GPU, ainsi que les compromis de mémoire et de vitesse :
https://github.com/SYSTRAN/faster-whisper

## Lancer l'interface

Dans un second terminal, depuis le répertoire `frontend` :

```bash
python -m http.server 5173
```

Ouvrir http://127.0.0.1:5173

## Exécuter les tests

Depuis le répertoire `backend`, avec l'environnement virtuel activé :

```bash
pip install -r requirements-dev.txt
pytest -q
```

Les tests utilisent un fournisseur fictif isolé pour vérifier le contrat API ;
ils ne prétendent pas mesurer la qualité du modèle Whisper.

## Langues et limites

Le connecteur Whisper reçoit les codes de langue `fr`, `so` et `ar`.
Le choix de l'afar retourne une réponse explicite indiquant qu'un moteur
spécifique est requis. La qualité de Whisper pour le somali et les variétés
d'arabe utilisées par les locuteurs ciblés doit faire l'objet d'une évaluation
locale, avec des locuteurs et des audios autorisés.

La valeur de probabilité retournée concerne la détection de langue par le modèle ;
elle ne constitue pas un score de confiance de chaque mot transcrit.

## Sécurité et limites de production

Le prototype n'est pas destiné à une mise en production. La validation MIME
et la limite de taille constituent des contrôles de base, pas une analyse
complète du contenu audio. Il manque notamment l'authentification, les limites
de débit, l'analyse antivirus, une politique de conservation, la supervision,
le stockage sécurisé et les contrôles de déploiement. Ne lui transmettre aucun
enregistrement personnel, confidentiel ou sensible.
