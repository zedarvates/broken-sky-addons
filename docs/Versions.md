# Historique des versions

## 27 décembre 2026 · Documentation illustrée

Le panneau affiche les modifications et les apports avant installation. Chaque version dispose de notes en français et en anglais. La navigation permet de lire chaque fiche avant de confirmer le lot. Le wiki illustre cette procédure et la restauration. Les cinq paquets gardent leur numéro de version et leurs réglages.

## 26 décembre 2026 · Première publication des cinq paquets 1.0.0

[Publication initiale](https://github.com/zedarvates/broken-sky-addons/commit/255869cb64c385c6bf0957d1b9badf5f39b15c46) · [Contrôle GitHub Actions](https://github.com/zedarvates/broken-sky-addons/actions/runs/52020126601)

| Add-on | Version | Apport |
| --- | --- | --- |
| Caldeira Dungeon | 1.0.0 | Regroupe les paramètres de connexion et les règles du donjon. |
| P2P Trade | 1.0.0 | Permet de régler la portée et le délai d’échange séparément. |
| UO Respawn Override | 1.0.0 | Associe un délai de réapparition à une créature. |
| LLM Bots | 1.0.0 | Définit la population, le délai de réponse et le seuil de confiance. |
| Compact Tracker | 1.0.0 | Ajuste la place occupée par le suivi des quêtes. |

### Évolution du panneau F1

Le panneau affiche désormais la version de chaque configuration et ouvre ses réglages avec une roue crantée. La vérification manuelle consulte GitHub. Le joueur peut examiner les versions proposées, confirmer un lot, conserver ses valeurs personnalisées et restaurer la version précédente.

Les contrôles portent sur l’identité du module, la compatibilité, les valeurs autorisées et l’empreinte SHA-256. GitHub Actions vérifie que les catalogues correspondent aux fichiers des paquets. Le jeu ne télécharge aucun exécutable par ce mécanisme.

### Versions réservées aux essais

**Caldeira 1.1.0** reprend les paramètres de 1.0.0 pour tester le changement de version. **P2P Trade 1.0.10** propose 8 m et 90 s au lieu de 6 m et 60 s. Ces deux configurations existent uniquement dans le catalogue de démonstration.

## Pour documenter la prochaine publication

Indiquer la date, le module et les versions avant et après. Préciser le bénéfice en jeu, les changements de valeurs par défaut, les éventuelles actions côté serveur et la procédure de retour arrière. Ajouter un lien vers le commit et les résultats des tests.
