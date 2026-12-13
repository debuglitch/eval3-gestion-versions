# Évaluation sommative 3 : gestion de code avec GitHub Desktop

Auteur : Amine Si Ammour
Programme : Programmation informatique, Collège La Cité

## À propos du dépôt

Ce dépôt a été créé pour l'exercice de gestion de versions de l'évaluation sommative 3. Le but était de gérer un petit projet avec un outil graphique (GitHub Desktop) : créer un dépôt local, le publier sur GitHub, travailler avec des branches, fusionner, puis créer un livrable.

## Contenu

```
exercice/
    test.py        petit programme Python qui calcule une moyenne de notes
README.md          ce fichier (documentation du livrable)
```

Le dossier « suite exercice » (avec un fichier Word à mon nom) est ajouté plus tard, dans la branche branche2.

## Exécuter le programme

Il faut avoir Python 3 installé. Dans un terminal, à la racine du dépôt :

```
python exercice/test.py
```

Résultat attendu :

```
Bonjour! Ceci est mon fichier de test pour l'exercice Git.
Notes : [78, 85, 92, 70]
Moyenne : 81.2
```

## Livrable

La version v1.0 est le livrable créé à partir de la branche main, juste après le premier commit du dossier « exercice ». Le fichier ZIP se télécharge dans la section Releases du dépôt (Source code (zip)).

## Démarche suivie

1. Création du dépôt local dans GitHub Desktop, puis publication sur GitHub.
2. Ajout du dossier « exercice », commit et push sur main.
3. Création du livrable v1.0 à partir de main.
4. Création de branche1 à partir de main, puis publication sur GitHub.
5. Modification de test.py dans branche1 (ajout de la fonction afficher_mention), commit et push.
6. Fusion de branche1 dans main, en local avec GitHub Desktop et en ligne avec une pull request.
7. Suppression de branche1 (en local et sur GitHub).
8. Création de branche2 à partir du nouveau main, ajout du dossier « suite exercice », commit et push.
9. Ajout d'un collaborateur sur GitHub et acceptation de l'invitation.
