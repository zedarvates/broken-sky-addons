# Broken Sky Add-ons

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
