# CannonBall pour Sailfish OS

Port du [moteur de Chris White et de son équipe](https://github.com/djyt/cannonball)
à partir du commit `27493ebf62be3498dff93ed6a45e8e2db819bae1`.
Le numéro 0.1 est celui du paquet Sailfish.

## Premier lancement

Le moteur attend les fichiers de la révision B d’OutRun. Aucun fichier de ROM
n’est fourni. Au premier lancement, le moteur crée son dossier et affiche
une aide si les fichiers manquent. Touche l’aide pour fermer l’application.

La [liste du projet](engine/roms/roms.txt) est également installée dans
`/usr/share/cannonball/roms.txt`. Place tes fichiers décompressés dans
`/home/defaultuser/.local/share/org.cannonball/cannonball/roms/`, puis relance.
Le fichier config.xml se trouve dans le dossier parent. Les modifications
locales sont conservées lors des mises à jour.

## Commandes prévues

Tiens le téléphone à l’horizontale, haut du téléphone à gauche.

- **+1** ajoute un crédit et **GO** démarre.
- Maintiens la flèche gauche ou droite pour tourner. Les deux à la fois freinent.
- L’accélération devient automatique au premier appui. La boîte est automatique.
- Le menu de configuration d’origine est désactivé par défaut pour le tactile.

L’écran de démarrage sans ROM et la course sont deux chemins distincts.
La course et ses commandes nécessitent une validation avec les fichiers originaux.

## Compilation et licence

Avec le SDK Sailfish OS, lance `sfdk -c target=SailfishOS-5.1.0.11-aarch64 build`.
Le script `./deploy.sh` compile, installe et lance le RPM sur le téléphone
désigné par PHONE ou .phone. Le jeu utilise SDL2 et les en-têtes Boost 1.74
du paquet Debian libboost1.74-dev 1.74.0+ds1-21 dans vendor.
Le script artwork.py régénère les icônes et les textes avec Pillow et DejaVu Sans.

La [licence de CannonBall](engine/docs/license.txt) interdit la vente et
l’usage commercial. En cas de redistribution de la version modifiée, joindre
les sources complètes requises, les avis et les conditions de licence.
Conserver les sources modifiées dans engine, les en-têtes vendor et les
fichiers du portage. Exclure les données personnelles, .phone et les ROM.

## Audio du paquet 0.1-5

SDL2 utilise le pilote par défaut de Sailfish. La réserve audio initiale
est réglée à 195 ms plus un bloc de 1024 échantillons. Le moteur rattrape
les retards de présentation en calculant si nécessaire plusieurs étapes
avant d’afficher l’image suivante. Cela peut décaler les bruitages.
Le compteur de manque de données est cumulatif depuis le démarrage du son.
