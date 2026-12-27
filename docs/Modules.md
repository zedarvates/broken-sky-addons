# Les cinq add-ons en version 1.0.0

Dans **F1 → Addons**, clique sur la roue crantée puis sur **Save** pour enregistrer. **Cancel** ou **Échap** abandonne le brouillon. L’interrupteur permet de choisir les modules actifs au prochain lancement.

| Module et fichier | Apport | Réglages d’origine |
| --- | --- | --- |
| [Caldeira Dungeon](../packages/caldeira.json) | Préparer une partie de donjon et choisir le port du service | Difficulté normale, 45 min, port 8765, appairage du personnel activé |
| [P2P Trade](../packages/p2p_trade.json) | Limiter la distance et la durée d’un échange entre joueurs | 6 m, 60 s |
| [UO Respawn Override](../packages/west_field_respawn.json) | Régler le délai de réapparition d’une créature | `cr_driftstone`, 60 s |
| [LLM Bots](../packages/jev_bots.json) | Limiter le nombre de bots et fixer un seuil de confiance | 2 bots, délai de 5 s, seuil de 85 % |
| [Compact Tracker](../packages/compact.json) | Garder le suivi des quêtes lisible en ajustant sa densité | 3 quêtes, espacement de 2 |

## Ce qui change après le redémarrage

En mode autonome, le client reprend les réglages de P2P Trade et Compact Tracker. Pour Caldeira, le plugin Unreal utilise l’activation et le port. L’hôte doit appliquer les règles du donjon et les préréglages de réapparition et de bots. La mention **Locked** signifie que l’environnement de l’hôte impose la valeur.

## Deux exemples de réglages

**Caldeira Dungeon** · Le brouillon montre une difficulté élevée et 55 minutes. Dans cet essai, le joueur annule et conserve les valeurs d’origine.

![Brouillon de Caldeira avec difficulté hard et limite de 55 minutes](screenshots/addons_caldeira.png)

**P2P Trade** · Dans cet essai indépendant, la portée et le délai ont tous deux été personnalisés. Une mise à jour conserve donc les deux valeurs.

![Échange réglé à 7 mètres et 70 secondes](screenshots/addons_trade.png)
