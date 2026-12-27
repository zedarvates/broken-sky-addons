# Installer une mise à jour et revenir en arrière

Dans Broken Sky en mode autonome, ouvre **F1 → Addons**. Le numéro affiché correspond à la configuration de l’add-on. Le bouton **Check updates** consulte GitHub sans demander de compte. Les réglages installés restent disponibles hors ligne.

| État | Que faire ? |
| --- | --- |
| **Installed** | Le paquet est présent. Lance une vérification pour connaître les versions disponibles. |
| **Up to date** | Le dernier contrôle n’a trouvé aucune version plus récente pour ce paquet. |
| **Update** | Clique pour examiner le changement de version de cette ligne. |
| **Update all (0)** | Aucune mise à jour admissible. Le bouton reste désactivé. |
| **Restore** | Ouvre la confirmation de retour à la version précédente. |
| **Update blocked** ou **Unavailable** | Vérifie la compatibilité et l’intégrité du paquet. En cas d’échec de connexion, garde les réglages locaux et réessaie plus tard. |

## Exemple illustré sur un profil de test

Les captures suivantes utilisent le [catalogue de démonstration](../tests/demo.json). Les versions **1.1.0** et **1.0.10** servent uniquement à cet essai. Le [catalogue public du jeu](../catalog.json) contient les cinq versions 1.0.0.

### 1. Vérifier les versions

Après **Check updates**, deux lignes proposent une mise à jour. Pour les traiter ensemble, choisis **Update all (2)**.

![Deux mises à jour proposées pour Caldeira et P2P Trade](screenshots/github_available.png)

### 2. Lire les modifications et les apports

Clique sur **Update** pour ouvrir la fiche de la version proposée. La rubrique **Modifications** décrit les changements. **Apports** explique ce que tu y gagnes. Les notes viennent du catalogue GitHub et suivent la langue du jeu en français et en anglais. Si les notes manquent, le panneau le signale.

Dans **Update all**, navigue avec **Prev** et **Suivant**. Le compteur indique la position dans le lot. Ici, la deuxième fiche présente P2P Trade 1.0.10.

![Notes GitHub de P2P Trade en français avant confirmation du lot](screenshots/notes-fr.png)

**Annuler** laisse les deux configurations intactes. **Confirm all (2)** installe les deux configurations du lot, même si tu ne consultes qu’une fiche. Pour en installer une seule, annule et clique sur **Update** dans la ligne correspondante.


### 3. Comprendre les valeurs conservées

Pour cet essai, seule la portée de P2P Trade avait été personnalisée. La nouvelle configuration propose **8 m et 90 s**. Le joueur conserve ses **7 m** et récupère le nouveau délai de **90 s**. L’interrupteur reste activé.

![P2P Trade activé avec une portée de 7 mètres et un délai de 90 secondes](screenshots/github_installed.png)

### 4. Restaurer une version

Après redémarrage, clique sur **Restore 1.0.0** puis **Confirm** pour chaque ligne à restaurer. Le jeu conserve une version de retour par module. Ici, le délai revient à **60 s**, la portée reste à **7 m** et les deux modules retrouvent leur version 1.0.0.

![Retour aux versions 1.0.0 avec la portée personnalisée conservée](screenshots/restored.png)
