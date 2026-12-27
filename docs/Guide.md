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

### 2. Vérifier la liste avant de confirmer

**Cancel** laisse les deux configurations intactes. **Confirm** enregistre les paquets sélectionnés dans le profil local. Seules les configurations JSON sont concernées.

![Confirmation des passages à Caldeira 1.1.0 et P2P Trade 1.0.10](screenshots/github_confirm.png)

### 3. Comprendre les valeurs conservées

Pour cet essai, seule la portée de P2P Trade avait été personnalisée. La nouvelle configuration propose **8 m et 90 s**. Le joueur conserve ses **7 m** et récupère le nouveau délai de **90 s**. L’interrupteur reste activé.

![P2P Trade activé avec une portée de 7 mètres et un délai de 90 secondes](screenshots/github_installed.png)

### 4. Restaurer une version

Après redémarrage, clique sur **Restore 1.0.0** puis **Confirm** pour chaque ligne à restaurer. Le jeu conserve une version de retour par module. Ici, le délai revient à **60 s**, la portée reste à **7 m** et les deux modules retrouvent leur version 1.0.0.

![Retour aux versions 1.0.0 avec la portée personnalisée conservée](screenshots/restored.png)
