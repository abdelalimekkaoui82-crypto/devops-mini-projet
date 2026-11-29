# Mini-Projet DevOps


## Informations
- **Membre :** Mekkaoui Abdelali


## 🔗 Lien du Dépôt
- [Cliquez ici pour voir le dépôt](https://github.com/abdelalimekkaoui82-crypto/devops-mini-projet)


##  Preuves de Fonctionnement

Les preuves (Captures d'écran) sont disponibles dans le rapport déposé sur la plateforme Elearn. Vous pouvez également consulter les résultats directement sur ce dépôt :

- **Succès du Pipeline :** Onglet **Actions** (Les 3 étapes Build, Test et Deploy sont au vert).
- 
- **Publication de l'image Docker :** Onglet **Packages** (L'image a été publiée avec succès sur le GitHub Container Registry).


## ⚙️ Difficultés rencontrées et solutions

1.	Problème d’incompatibilité des dépendances (Erreur Werkzeug) :

· Difficulté : Lors du premier lancement du pipeline, l’étape des tests (pytest) a échoué avec l’erreur AttributeError: module ‘werkzeug’ has no attribute ‘__version__’. Cela était dû à un conflit entre les versions de Flask et de Werkzeug.

· Solution : J’ai modifié le fichier requirements.txt en supprimant les versions strictes (ex: Flask==2.3.2) pour laisser GitHub installer automatiquement les versions les plus récentes et compatibles.

2.	Gestion de la persistance des données avec Docker :

· Difficulté : S’assurer que les contacts ajoutés dans le fichier contacts.csv ne soient pas perdus lors du redémarrage ou de la suppression du conteneur.

· Solution : J’ai configuré un volume Docker (-v $(pwd)/data:/app/data) dans le fichier ci-cd.yml lors de la commande docker run, garantissant ainsi la persistance des données sur la machine hôte.


   
