# Open Cloud : publication, passes et produits développeur

Vérifié le 23 déc. 2026 sur la documentation Roblox. Les API passes et produits sont marquées « Beta » : en cas d'erreur inattendue, relire la page de référence avant d'insister.

- Passes : https://create.roblox.com/docs/cloud/reference/features/game-passes
- Produits développeur : https://create.roblox.com/docs/cloud/reference/features/developer-products
- Publication d'un lieu : https://create.roblox.com/docs/cloud/guides/usage-place-publishing

## La clé (faite par l'utilisateur, une fois)

1. https://create.roblox.com/dashboard/credentials → Créer une clé API, **sur le compte utilisateur** (une clé de groupe ne peut pas recevoir la permission de publication).
2. Permissions, limitées aux expériences concernées :

| Usage | Permission |
|---|---|
| Publier un lieu | `universe` → `universe:publish` (et `universe-places:write` pour enregistrer sans publier) |
| Lire les passes | `game-pass:read` |
| Créer / modifier les passes | `game-pass:write` |
| Lire les produits | `developer-product:read` |
| Créer / modifier les produits | `developer-product:write` |

3. La ranger dans l'environnement de la machine où tourne le script :
   - bash / WSL : `export ROBLOX_API_KEY='…'` (dans `~/.bashrc` pour la garder)
   - PowerShell : `setx ROBLOX_API_KEY "…"` puis rouvrir le terminal

Claude ne voit pas la clé, ne la demande pas, ne la saisit pas. Si le script dit qu'elle manque, donner ces trois étapes à l'utilisateur et continuer par Chrome en attendant. Une erreur 403 veut dire qu'il manque une permission ou que l'expérience n'est pas dans la liste de la clé.

## Où lancer le script

Là où se trouvent à la fois la clé et l'accès à `apis.roblox.com` : le terminal du PC de l'utilisateur (WSL ou PowerShell). L'espace de travail cloud et le shell isolé du bureau n'ont en général ni l'un ni l'autre. Python 3.9 ou plus, aucune dépendance à installer.

## Le manifeste `monetization.json`

À la racine du projet, versionné avec le code :

```json
{
  "universeId": 1234567890,
  "placeId": 9876543210,
  "luauOutput": "src/shared/MonetizationIds.luau",
  "passes": [
    {
      "key": "DoubleCash",
      "name": "x2 Cash",
      "description": "Doubles the cash you earn. Permanent.",
      "price": 249,
      "icon": "art/passes/double-cash.png"
    }
  ],
  "products": [
    {
      "key": "BoostSmall",
      "name": "Cash Boost (15 min)",
      "description": "x2 cash for 15 minutes.",
      "price": 49
    }
  ]
}
```

- `key` : identifiant Luau, sert de nom dans le module généré. Ne plus le changer une fois créé.
- `name` : 50 caractères au plus, unique par type. C'est par lui que le script retrouve un élément déjà créé.
- `description` : 1000 caractères au plus.
- `price` : Robux entiers. `forSale` vaut `true` par défaut ; mettre `false` pour créer sans mettre en vente.
- `icon` : chemin relatif au manifeste, 5 Mo au plus. L'image passe par la modération avant d'être visible.
- `luauOutput` : où écrire le module Luau (par défaut `MonetizationIds.luau` à côté du manifeste).

Les prix viennent du code ou de l'utilisateur, jamais d'une estimation de Claude. S'il en manque un, le demander.

## Commandes

```bash
python scripts/roblox_cloud.py list    --manifest monetization.json
python scripts/roblox_cloud.py sync    --manifest monetization.json --dry-run
python scripts/roblox_cloud.py sync    --manifest monetization.json
python scripts/roblox_cloud.py publish --manifest monetization.json --file build/jeu.rbxl
python scripts/roblox_cloud.py luau    --manifest monetization.json
```

Toujours lancer `sync --dry-run` d'abord et lire le tableau : il dit ce qui serait créé, modifié, laissé. Lancer le vrai `sync` ensuite.

Ce que fait `sync` :

1. Liste les passes et produits de l'expérience.
2. Pour chaque entrée du manifeste : la retrouve par l'identifiant du fichier `.lock`, sinon par son nom ; la crée si elle n'existe pas ; la met à jour si le nom, la description, le prix ou la mise en vente ont changé.
3. Écrit `monetization.lock.json` (clé → identifiant) après chaque création, puis le module Luau.
4. Signale les éléments présents sur Roblox mais absents du manifeste, sans y toucher.

Si deux éléments portent déjà le même nom, le script s'arrête et demande lequel garder (à écrire dans le `.lock`). Il ne supprime jamais rien : un produit développeur ne se supprime pas, on le retire seulement de la vente avec `"forSale": false`.

`--push-icons` renvoie les images des éléments déjà créés (sinon l'image n'est envoyée qu'à la création, pour ne pas relancer la modération à chaque passage).

## Le module généré

```lua
-- Généré par roblox_cloud.py : ne pas modifier à la main.
return table.freeze({
	Passes = table.freeze({
		DoubleCash = 1234567, -- x2 Cash, 249 R$
	}),
	Products = table.freeze({
		BoostSmall = 7654321, -- Cash Boost (15 min), 49 R$
	}),
})
```

Deux façons de brancher : le jeu requiert ce module directement, ou bien on recopie les identifiants dans la table que le jeu utilise déjà (par exemple `Config.Shop`). Dans le second cas, vérifier qu'aucun identifiant n'est resté à 0 : beaucoup de boutiques affichent « Bientôt » pour un identifiant nul, et l'achat ne se déclenche pas.

Côté jeu, les prix affichés doivent venir de `MarketplaceService:GetProductInfo` et non d'une constante : avec la tarification gérée ou régionale, le prix réel varie selon le joueur.

## Publication

`publish` envoie le fichier à `PATCH /assets/v1/assets/{placeId}`, suit l'opération jusqu'au bout et affiche le numéro de version. `--save-only` enregistre sans publier.

Limites à connaître :

- Le lieu doit déjà exister. La première publication d'une expérience se fait depuis Studio.
- Les lieux contenant `SurfaceAppearance`, `PartOperation`, `EditableImage`, `EditableMesh` ou `BaseWrap` ne sont pas mis à jour par l'API. Le script refuse l'envoi s'il en repère ; sa recherche est fiable sur un `.rbxlx` et incertaine sur un `.rbxl` binaire, donc en cas de doute construire en `.rbxlx` ou vérifier dans les sources.
- Publier remplace la version en ligne. Les serveurs déjà ouverts gardent l'ancienne version jusqu'à leur fermeture.

Si l'API refuse ou si le lieu est concerné par la limite ci-dessus : ouvrir le fichier dans Roblox Studio sur le PC et faire Fichier → Publier sur Roblox (Alt+P), puis vérifier la version dans le Creator Hub.

## Ce que l'API ne fait pas

Questionnaire de classification, Gérer l'audience, genre, icône et miniatures du lieu, liens sociaux, événements, notifications, badges : tout cela passe par le Creator Hub dans Chrome (`creator-hub.md`).
