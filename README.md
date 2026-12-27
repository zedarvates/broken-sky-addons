# Broken Sky Add-ons

[Wiki français](https://github.com/zedarvates/broken-sky-addons/wiki) · [Les cinq add-ons](docs/Modules.md) · [Guide illustré](docs/Guide.md) · [Historique des versions](docs/Versions.md)

Ouvre **F1 → Addons → Check updates** pour consulter les versions disponibles. Les cinq configurations de la première publication sont en **1.0.0**. Cette capture montre le résultat de la vérification du catalogue public dans Unreal Engine 5.9.

![Panneau F1 après vérification des cinq add-ons sur GitHub](docs/screenshots/live_github.png)

## English guide

Configuration packages for the standalone development panel **F1 → Addons**.

| Package | Purpose |
| --- | --- |
| Caldeira Dungeon | Dungeon difficulty, time limit and port |
| P2P Trade | Distance and timeout |
| UO Respawn Override | Creature and respawn delay |
| LLM Bots | Population, timeout and confidence |
| Compact Tracker | Quest count and spacing |

Choose **Check updates** to fetch `catalog.json` from the main branch. Review and confirm one package or a batch. Activation and explicit overrides survive an update. Restore switches back to the previous version. Restart to apply local startup settings. Server presets require separate host configuration.

## Publishing a configuration

1. Keep previous files intact. Copy the package into a new JSON file in `packages/`, increase its numeric x.y.z version and change the supported settings.
2. Run `python3 tests/catalog.py` and `python3 tests/catalog.py --check`. Commit the package and generated catalogues together. Review all changes before merging to main. The game reads main directly, so use a pull request and wait for CI before merging.
3. In a separate test profile check the version, overrides and rollback. `tests/demo.json` is a synthetic feed for integration tests only.

Each catalogue carries the exact JSON text and SHA-256 of every package. GitHub repository access controls and HTTPS provide the trust boundary. Digests detect inconsistent content. This format distributes configuration data only. Keep credentials, saves, native code and local profiles out of this repository.

## Notes de version dans F1

Pour chaque version, ajoutez dans [notes.json](notes.json) une entrée sous le même identifiant de paquet et le même numéro de version. Les champs `changes` et `benefits` indiquent respectivement ce qui change et ce que le joueur y gagne. Renseignez les deux champs en français (`fr`) et en anglais (`en`), en texte simple, sur 100 caractères au maximum par champ et 32 par mot. Précisez les anciennes et nouvelles valeurs quand elles changent.

Régénérez les catalogues avec `python tests/catalog.py`, puis vérifiez-les avec `python tests/catalog.py --check`. Les notes suivent leur version dans la même réponse GitHub. Les configurations de démonstration restent réservées à `tests/demo.json`.
