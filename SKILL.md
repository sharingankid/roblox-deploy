---
name: roblox-deploy
description: Déploie un jeu Roblox de bout en bout à la place de l'utilisateur — build et publication du lieu, réglages du Creator Hub (Gérer l'audience, Infos sur le jeu, Classification du contenu, lieux, accès, localisation, liens sociaux, événements…), questionnaire de maturité IARC/Roblox, et création des passes et produits développeur en Robux avec recopie de leurs identifiants dans le code. À utiliser dès que l'utilisateur veut publier, déployer, sortir, mettre en ligne ou rendre public un jeu Roblox, remplir « gérer l'audience » ou « classification du contenu », créer ou mettre à jour des game passes / produits développeur / prix en Robux, ou vérifier qu'un jeu est prêt pour la sortie, même s'il ne prononce pas le mot « déploiement ».
---

# Déployer un jeu Roblox

Ce skill sert à faire toute la sortie d'un jeu Roblox sans que l'utilisateur ait à cliquer : publier le lieu, régler le Creator Hub, passer les questionnaires, créer les achats en Robux et brancher leurs identifiants dans le jeu.

Trois fichiers de référence, à lire au moment où on en a besoin :

- `references/creator-hub.md` — carte des 13 sections du menu d'une expérience (URL, champs, ce qu'on y fait, ce qu'on n'y touche pas). À lire avant de naviguer dans le Creator Hub.
- `references/questionnaire.md` — le questionnaire « Classification du contenu » question par question, et comment trouver chaque réponse dans le jeu. À lire avant de l'ouvrir.
- `references/open-cloud.md` — API Open Cloud (publication, passes, produits) et le script `scripts/roblox_cloud.py`. À lire avant toute création de passe/produit ou publication par API.

## Deux voies, choisir la bonne

| Tâche | Voie rapide | Voie de secours |
|---|---|---|
| Publier le lieu | `scripts/roblox_cloud.py publish` (Open Cloud) | Roblox Studio piloté sur le PC (Fichier → Publier sur Roblox) |
| Passes et produits développeur | `scripts/roblox_cloud.py sync` (Open Cloud) | Creator Hub dans Chrome (Monétisation → Passes / Produits développeur) |
| Questionnaires, audience, infos, icône, miniatures, liens, événements | Creator Hub dans Chrome (pas d'API) | — |

La voie API a besoin d'une clé Open Cloud. **La clé ne passe jamais par la conversation** : l'utilisateur la crée lui-même et la range dans la variable d'environnement `ROBLOX_API_KEY` de la machine où tourne le script (son PC, son WSL). Ne jamais la lui demander dans le chat, ne jamais la taper dans un champ, ne jamais l'écrire dans le dépôt. Si elle est absente, dire quelles permissions il faut (voir `references/open-cloud.md`) et continuer par la voie Chrome pour tout ce qui peut l'être.

Publier par API ne marche pas pour tous les lieux : un lieu qui contient des `SurfaceAppearance`, `PartOperation` (unions), `EditableImage`, `EditableMesh` ou `BaseWrap` n'est pas mis à jour par l'API. Dans ce cas, publier depuis Studio. Vérifier avant (`grep` dans le `.rbxlx`, ou dans le projet Rojo) plutôt que de découvrir après coup que rien n'a changé.

Pour Chrome, utiliser la session de l'utilisateur (déjà connectée à Roblox). Pour piloter Studio ou une autre application du PC, utiliser l'outil de contrôle du bureau que l'utilisateur préfère (chez Kevin : agent-desktop, pas l'outil d'ordinateur intégré).

## Déroulé

### 0. Cadrer (une minute, pas un interrogatoire)

Trouver, dans cet ordre : le dossier du projet, les documents du projet (état, compte rendu avant publication, décisions), puis seulement ensuite poser les questions qui restent, en une fois :

- Quelle expérience ? (nom ou `universeId` ; `placeId` du lieu de départ). S'ils ne sont pas connus, les lire dans l'URL du Creator Hub : `…/experiences/<universeId>/…/places/<placeId>/…`.
- Sortie **privée** (test) ou **publique** ? Par défaut : privée d'abord. Un jeu rendu public avec une sauvegarde ou des achats cassés perd ses premiers joueurs, et ce sont eux qui comptent pour la portée.
- Quels achats, à quels prix ? Les chercher dans le code (`Config.Shop`, table des prix, doc de monétisation) avant de demander.

Si l'expérience n'existe pas encore, il faut la créer une première fois depuis Studio (Fichier → Publier sur Roblox sous…) : l'API ne crée pas d'expérience.

### 1. Lire le jeu avant de remplir quoi que ce soit

Faire l'inventaire du contenu réel, parce que les questionnaires portent dessus et que Roblox compare les réponses au jeu. Noter, avec le fichier ou l'asset qui le prouve :

- combat, armes, dégâts sur des humanoïdes ou des non-humains, effets de sang (particules rouges au contact = sang), caméra (défaut Roblox ou vue subjective verrouillée) ;
- éléments effrayants ; langage ; alcool, tabac, drogue ; humour grossier ; thèmes de jeu d'argent ;
- achats : passes, produits, **récompenses aléatoires payantes** (caisses, œufs, roues) ;
- chat et communication entre joueurs, création libre (dessin, texte visible), partage de médias, IA générative, serveurs privés.

Ce relevé sert aux étapes 4 et 5. Le garder sous forme de tableau « question → réponse → preuve ».

### 2. Construire et publier le lieu

1. Build : `rojo build -o build/<jeu>.rbxl` si le projet est sous Rojo, sinon le fichier de lieu fourni.
2. Publier (API ou Studio, voir plus haut). Avec l'API, attendre la fin de l'opération et relever le numéro de version.
3. Vérifier : Creator Hub → Configurations → Lieux → le lieu → **Historique de la version** montre la nouvelle version comme publiée, et **Historique des activités** a une ligne « … a été publié.e ».

Publier un lieu ne rend pas le jeu public : l'accès se règle à l'étape 6.

### 3. Achats en Robux : créer, puis brancher les identifiants

Lire `references/open-cloud.md`. Principe :

1. Écrire (ou mettre à jour) `monetization.json` à la racine du projet à partir des prix trouvés dans le code.
2. `python scripts/roblox_cloud.py sync --manifest monetization.json` : liste ce qui existe déjà, crée ce qui manque, met à jour prix/description de ce qui a changé. Le script retrouve l'existant par son nom, parce qu'**un produit développeur ne se supprime pas** : un doublon reste pour toujours dans la liste.
3. Le script écrit `monetization.lock.json` (clé → identifiant) et un module Luau prêt à être requis. Recopier les identifiants là où le jeu les attend (par exemple `Config.Shop`), rebuild, republier.
4. Vérifier dans le code que chaque achat est réellement livré : `MarketplaceService.ProcessReceipt` pour les produits (idempotent, renvoie `PurchaseGranted` seulement après sauvegarde), `UserOwnsGamePassAsync` + `PromptGamePassPurchaseFinished` pour les passes. Créer un produit que le jeu ne livre pas, c'est faire payer un joueur pour rien.

Voie Chrome, si pas de clé : Monétisation → Passes → Créer (image, nom, description — **le formulaire de création n'a pas de prix**, il se règle ensuite dans la fiche du passe, onglet ventes) ; Monétisation → Produits développeur → Créer (nom, description, prix, « Item à vendre »). Relever chaque identifiant dans la liste (colonne « ID du produit », ou l'URL de la fiche).

Le nom et la description affichés doivent dire ce que l'achat fait vraiment. Si le jeu additionne les bonus, « x2 » est faux dès qu'un autre bonus est actif : le signaler à l'utilisateur plutôt que de le publier tel quel.

### 4. Infos sur le jeu (prérequis du questionnaire)

Paramètres de publication → **Infos sur le jeu** : nom (50 car.), description (1000 car.), genre et sous-genre. Tant que ces trois-là manquent, le bouton « Démarrer le questionnaire » reste grisé.

Le genre se verrouille plusieurs semaines après un changement (« Modifications restreintes jusqu'au … ») : le choisir avec soin et le faire confirmer s'il n'est pas évident.

Icône, miniatures et vidéo se règlent sur le **lieu de départ** (Configurations → Lieux → le lieu), pas ici.

### 5. Classification du contenu (le questionnaire)

Lire `references/questionnaire.md`, puis :

1. Remplir le tableau de réponses à partir du relevé de l'étape 1.
2. **Montrer ce tableau à l'utilisateur avant d'envoyer**, avec la note attendue et l'audience qu'elle ouvre. Un seul message, une seule validation.
3. Ouvrir Paramètres de publication → Classification du contenu → Démarrer le questionnaire (ou Modifier), répondre, aller jusqu'à l'aperçu (étape 4/4), comparer la note affichée à celle annoncée, puis envoyer.

**Les réponses décrivent le jeu, pas la note voulue.** « Passer le questionnaire » veut dire le remplir juste, vite et sans que l'utilisateur ait à le faire, pas choisir les réponses qui donnent la meilleure audience. Roblox relit les jeux : une réponse fausse entraîne une action de modération, le remplacement de la note, et à la répétition une sanction sur le jeu ou le compte. Si la note qui sort n'est pas celle que l'utilisateur vise (par exemple Kids/Select demandent Minimal ou Mild), le dire et proposer ce qu'il faudrait changer **dans le jeu** (retirer le sang, passer les caisses payantes en récompenses gratuites…), jamais dans les réponses.

Si une classification existante contredit le jeu (un jeu de tir noté « violence : non »), le signaler et proposer de la corriger : c'est un risque ouvert tant que ça reste ainsi.

Tout changement de contenu qui touche une réponse (ajout de combat, de caisses, de chat vocal) demande de renvoyer le questionnaire.

### 6. Gérer l'audience et l'accès

Paramètres de publication → **Gérer l'audience** :

- **Gérer l'accès** : « Tester le jeu » (privé) ou « Public », avec la case « Limiter aux testeurs et amis ». Passer en public seulement quand l'utilisateur l'a demandé pour ce jeu, et après le test privé de l'étape 7.
- **Atteignez plus de joueurs** : liste de contrôle pour toucher les moins de 16 ans. Relever l'état de chaque ligne et le rapporter. Ce que Claude peut faire : infos du jeu, questionnaire. Ce qui reste à l'utilisateur : vérification d'identité, validation en deux étapes, **paiement des frais en Robux**. Les 100 joueurs très engagés viennent du trafic.

Audience → **Paramètres avancés** : âge minimum, régions, appareils (Bureau, Téléphone, Tablette, Console, VR — ne cocher que ce qui a été testé), exclusion des recommandations (laisser décoché), accès gratuit ou payant, contrôle d'accès aux lieux, serveurs privés.

Lieu de départ → **Accès** : nombre maximum de joueurs par serveur et remplissage des serveurs.

### 7. Vérifier, puis rapporter

En accès privé d'abord : le jeu se lance, la sauvegarde tient après une déconnexion, un achat test passe et est livré, les sons et modèles se chargent. Ce qui ne peut pas être vérifié sans un vrai joueur, le dire.

Finir par un compte rendu court :

```
Publié : <jeu>, version <n>, accès <privé|public>
Classification : <note> — audience <…>
Achats créés : <nom> <prix> R$ → <id> (×N)
Identifiants recopiés dans : <fichier>
Reste à faire par toi : <identité, 2FA, frais, test sur téléphone…>
Non vérifié : <…>
```

## Ce qui demande un oui, et ce qui ne se fait pas

La demande « déploie X » couvre ce qu'elle nomme. Le reste se confirme une fois, en clair, avant d'agir :

- **Avec un oui explicite** : passer un jeu en public, envoyer le questionnaire (après avoir montré les réponses), changer le genre, mettre un prix ou le modifier s'il n'était pas donné, envoyer une notification ou créer un événement visible des joueurs, publier des messages rapides, restaurer une ancienne version, bannir un joueur, inviter ou retirer un collaborateur, importer une image sur le compte.
- **Jamais, c'est à l'utilisateur** : payer des Robux (frais Kids et Select, examen accéléré, publicités dans le Gestionnaire des annonces), vérifier son identité, activer la validation en deux étapes, saisir un mot de passe ou une clé API, accepter des conditions (Commerce, tarification gérée, essais gratuits) sans qu'il les ait lues.

Deux jeux en même temps : faire chaque étape pour un jeu avant de passer à l'autre, et vérifier l'`universeId` dans l'URL avant chaque enregistrement. Se tromper d'expérience est l'erreur la plus facile ici.

Le Creator Hub change souvent (libellés, nouvelles sections, seuils). Si l'écran ne correspond pas à `references/creator-hub.md`, se fier à l'écran, relire la page d'aide liée, et le dire dans le compte rendu.
