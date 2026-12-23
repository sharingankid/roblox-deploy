# roblox-deploy

Skill pour déployer un jeu Roblox de bout en bout : publication du lieu, réglages du Creator Hub, questionnaire de classification du contenu, et création des passes et produits développeur en Robux.

## Contenu

| Fichier | Rôle |
|---|---|
| `SKILL.md` | Déroulé du déploiement et règles de validation |
| `references/creator-hub.md` | Les 13 sections du menu d'une expérience |
| `references/questionnaire.md` | Le questionnaire de classification, question par question |
| `references/open-cloud.md` | Clé API, format du manifeste, commandes |
| `scripts/roblox_cloud.py` | Publication et synchronisation des achats (Python 3.9+, sans dépendance) |

## Installation

```bash
git clone https://github.com/sharingankid/roblox-deploy.git ~/.claude/skills/roblox-deploy
```

## Script seul

```bash
export ROBLOX_API_KEY='…'
python scripts/roblox_cloud.py sync --manifest monetization.json --dry-run
python scripts/roblox_cloud.py sync --manifest monetization.json
python scripts/roblox_cloud.py publish --manifest monetization.json --file build/jeu.rbxl
```

Le format de `monetization.json` et les permissions de la clé sont dans `references/open-cloud.md`. La clé API ne doit jamais être ajoutée au dépôt.

## État

Le script a été testé contre une API simulée en local, pas encore contre Roblox.
