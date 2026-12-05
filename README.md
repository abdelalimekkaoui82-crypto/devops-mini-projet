# Mini-Projet DevOps - Annuaire de Contacts

## 1. Membre de l'équipe
- **Nom et Prénom** : Mekkaoui Abdelali (Monôme)
- **Lien du dépôt GitHub** : [https://github.com/abdelalimekkaoui82-crypto/devops-mini-projet](https://github.com/abdelalimekkaoui82-crypto/devops-mini-projet)

---

## 2. Objectif du projet
Industrialiser le cycle de vie de l'application web Flask (Annuaire de contacts) en utilisant Docker et GitHub Actions (CI/CD). Le pipeline s'exécute automatiquement à chaque push sur la branche `main`.

---

## 3. Architecture du Pipeline CI/CD (3 Étapes)
Le pipeline est composé de 3 étapes séquentielles distinctes :
1. **Build** : Installation des dépendances, construction de l'image Docker et publication vers GitHub Container Registry (GHCR).
2. **Test** : Exécution automatique de la suite de 4 tests (Pytest) dans un environnement propre.
3. **Deploy** : Récupération de l'image depuis le registre, démarrage du conteneur avec un volume persistant pour `contacts.csv`, et vérification du bon démarrage de l'application sur le port 5000 via `curl`.

---

## 4. Preuves de fonctionnement (Captures d'écran)

### A. Succès du Pipeline CI/CD (Les 3 étapes en vert)
*Ci-dessous, la capture d'écran montrant les étapes `build`, `test` et `deploy` réussies :*

![Succès du Pipeline](images/pipeline.png)

### B. Succès des tests automatisés (Pytest)
*Ci-dessous, la capture d'écran prouvant que les 4 tests ont été exécutés avec succès (`4 passed`) :*

![Succès des tests](images/tests.png)

### C. Publication de l'image dans le registre (GHCR)
*Ci-dessous, la capture d'écran montrant l'image Docker publiée dans GitHub Packages :*

![Publication de l'image](images/package.png)

---

## 5. Difficultés rencontrées et solutions apportées

### Difficulté 1 : Conflit de dépendances (Erreur Werkzeug)
- **Problème** : Lors du premier lancement, l'étape des tests (`pytest`) a échoué avec l'erreur `AttributeError: module 'werkzeug' has no attribute '__version__'`. Cela était dû à un conflit entre les versions strictes de Flask et de Werkzeug.
- **Solution** : J'ai modifié le fichier `requirements.txt` en supprimant les versions strictes (ex: `Flask==2.3.2`) pour laisser GitHub installer automatiquement les versions les plus récentes et compatibles.

### Difficulté 2 : Gestion de la persistance des données avec Docker
- **Problème** : S'assurer que les contacts ajoutés dans le fichier `contacts.csv` ne soient pas perdus lors du redémarrage ou de la suppression du conteneur.
- **Solution** : J'ai configuré un volume Docker (`-v $(pwd)/data:/app/data`) dans le fichier `ci-cd.yml` lors de la commande `docker run`, garantissant ainsi la persistance des données sur la machine hôte.

### Difficulté 3 : Erreur d'indentation dans le fichier de test
- **Problème** : Une erreur `IndentationError: unexpected indent` a causé l'échec du pipeline lors de la modification du fichier `test_app.py` directement sur l'interface GitHub.
- **Solution** : Correction de l'alignement du code (suppression des espaces superflus en début de ligne) et validation par un nouveau commit, permettant au pipeline de repasser au vert.
