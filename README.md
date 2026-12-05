# Mini-Projet DevOps — Annuaire de Contacts

## 👤 Membre de l'équipe
- Mekkaoui Abdelali (Monôme)

## 🔗 Lien du dépôt
https://github.com/abdelalimekkaoui82-crypto/devops-mini-projet

## 🐳 Containerisation
- Dockerfile basé sur `python:3.11-slim`
- Application exposée sur le port **5000**
- Persistance des données via un volume Docker monté sur `/app/data`

## ⚙️ Pipeline CI/CD (GitHub Actions)
Le pipeline s'exécute automatiquement à chaque push sur la branche `main` et comporte **3 étapes séquentielles distinctes** :
1. **Build** : Construction de l'image Docker et publication vers GitHub Container Registry (GHCR).
2. **Test** : Exécution de la suite de tests avec `pytest`.
3. **Deploy** : Récupération de l'image, démarrage du conteneur avec le volume persistant, et vérification automatique du démarrage de l'application sur le port 5000 via `curl`.

## 📸 Preuves de fonctionnement

### 1. Succès du Pipeline CI/CD (3 étapes vertes)
*(Remplacez par le nom de votre image de pipeline)*
![Pipeline](images/pipeline.png)

### 2. Exécution réussie des tests (pytest)
*(Remplacez par le nom de votre image de test)*
![Pytest](images/test.png)

### 3. Publication de l'image dans GitHub Packages
*(Remplacez par le nom de votre image de package)*
![Package](images/package.png)

## ⚠️ Difficultés rencontrées et solutions

### 1. Conflit de dépendances (Werkzeug)
- **Difficulté** : Échec des tests `pytest` avec l'erreur `AttributeError: module 'werkzeug' has no attribute '__version__'`, causée par un conflit de versions entre Flask et Werkzeug.
- **Solution** : Modification du fichier `requirements.txt` en supprimant les versions strictes pour permettre l'installation automatique des versions les plus récentes et compatibles.

### 2. Gestion de la persistance des données avec Docker
- **Difficulté** : S'assurer que les contacts ajoutés dans `contacts.csv` ne soient pas perdus lors du redémarrage ou de la suppression du conteneur.
- **Solution** : Configuration d'un volume Docker (`-v $(pwd)/data:/app/data`) dans la commande `docker run` du pipeline, garantissant la persistance des données sur la machine hôte.
