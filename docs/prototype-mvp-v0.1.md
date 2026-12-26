# Prototype MVP — version 0.1

## Objectif

Cette première livraison met en place le squelette technique de DJIBOUTI IS FAHAN : une interface web, une API FastAPI et un point d'extension pour les moteurs de reconnaissance vocale (ASR).

## État réel des fonctionnalités

| Fonction | État |
|---|---|
| Interface web responsive | Squelette initial disponible |
| Choix français / somali / arabe / afar | Disponible dans l'interface |
| Prise en compte visuelle RTL arabe | Prévue dans l'interface |
| API de santé | Implémentée |
| Liste des langues | Implémentée |
| Contrôle du format et de la taille audio | Implémenté |
| Transcription réelle | Non disponible : aucun moteur ASR branché |
| Traduction automatique | Non implémentée |
| Synthèse vocale | Non implémentée |
| Comptes et authentification | Non implémentés |
| Stockage audio persistant | Non implémenté |

L'API refuse explicitement de produire une transcription fictive lorsque le moteur ASR n'est pas configuré. Les fichiers reçus ne sont pas enregistrés sur disque par cette version.

## Lancer le backend

Depuis le répertoire backend :

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Sous Windows, activer l'environnement avec `.venv\\Scripts\\activate`.

API : http://127.0.0.1:8000  
Documentation interactive : http://127.0.0.1:8000/docs  
Santé : http://127.0.0.1:8000/api/health

## Lancer l'interface

Dans un second terminal, depuis le répertoire frontend :

```bash
python -m http.server 5173
```

Ouvrir http://127.0.0.1:5173

## Prochaine étape technique

1. Ajouter des tests automatisés pour les endpoints et les contrôles de fichiers.
2. Choisir un moteur ASR après vérification de sa licence, de ses dépendances et de ses performances sur des enregistrements autorisés.
3. Développer un adaptateur par moteur afin de pouvoir les remplacer.
4. Mettre en place une file de tâches et un stockage sécurisé uniquement après définition des règles de conservation et de consentement.
5. Évaluer les résultats séparément pour les quatre langues.

## Limites de sécurité

Le prototype n'est pas destiné à une mise en production. Il ne comprend ni authentification, ni antivirus, ni stockage sécurisé, ni limitation de débit complète, ni supervision. Ne lui transmettre aucun enregistrement personnel, confidentiel ou sensible.
