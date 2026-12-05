# Mini-Projet DevOps

## Membre de l'équipe (Monôme)
- Mekkaoui Abdelali

## Lien du dépôt
https://github.com/abdelalimekkaoui82-crypto/devops-mini-projet

## Captures d'écran prouvant le succès du pipeline (les 3 étapes en vert)
![Pipeline CI/CD](images/pipeline.png.png)

## Publication de l'image dans le registre
![GitHub Packages](images/package.png.png)

## Preuve de l'exécution des tests
![Tests pytest](images/tests.png.png)

## Difficultés rencontrées et solutions apportées

### 1. Problème d'incompatibilité des dépendances (Erreur Werkzeug)
- **Difficulté** : Lors du premier lancement du pipeline, l'étape des tests (pytest) a échoué avec l'erreur `AttributeError: module 'werkzeug' has no attribute '__version__'`. Cela était dû à un conflit entre les versions de Flask et de Werkzeug.
- **Solution** : J'ai modifié le fichier `requirements.txt` en supprimant les versions strictes (ex: `Flask==2.3.2`) pour laisser GitHub installer automatiquement les versions les plus récentes et compatibles.

### 2. Gestion de la persistance des données avec Docker
- **Difficulté** : S'assurer que les contacts ajoutés dans le fichier `contacts.csv` ne soient pas perdus lors du redémarrage ou de la suppression du conteneur.
- **Solution** : J'ai configuré un volume Docker (`-v $(pwd)/data:/app/data`) dans le fichier `ci-cd.yml` lors de la commande `docker run`, garantissant ainsi la persistance des données sur la machine hôte.
