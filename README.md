# Mini-Projet DevOps - Annuaire de Contacts

## 👥 Informations
- **Membre :** Mekkaoui Abdelali

## 🔗 Lien du Dépôt
- [Cliquez ici pour voir le dépôt](https://github.com/abdelalimekkaoui82-crypto/devops-mini-projet)

## 📸 Preuves de Fonctionnement
Les preuves (Captures d'écran) sont disponibles dans le rapport déposé sur la plateforme Elearn. Vous pouvez également consulter les résultats directement sur ce dépôt :
- **Succès du Pipeline :** Onglet **Actions** (Les 3 étapes Build, Test et Deploy sont au vert).
- **Publication de l'image Docker :** Onglet **Packages** (L'image a été publiée avec succès sur le GitHub Container Registry).

## ⚙️ Difficultés rencontrées et solutions

1. **Problème d'incompatibilité des dépendances (Erreur Werkzeug) :**
   - *Difficulté :* Lors du premier lancement du pipeline, l'étape des tests a échoué avec une erreur `AttributeError: module 'werkzeug' has no attribute '__version__'`.
   - *Solution :* Nous avons modifié le fichier `requirements.txt` en supprimant les versions strictes pour laisser le système installer les versions compatibles.

2. **Gestion des volumes Docker :**
   - *Difficulté :* Assurer la persistance des données du fichier `contacts.csv`.
   - *Solution :* Configuration d'un volume Docker dans le fichier `ci-cd.yml` via la commande `docker run -v ...` pour garantir que les données ne soient pas perdues après le redémarrage.
