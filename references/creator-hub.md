# Carte du Creator Hub pour une expérience

Relevé le 23 déc. 2026 sur create.roblox.com (interface en français). Base de toutes les URL :

```
https://create.roblox.com/dashboard/creations/experiences/<universeId>/
```

La liste des expériences est sur `/dashboard/creations`. L'`universeId` est dans l'URL de chaque carte.

Le menu d'une expérience a 13 entrées. Pour chacune : ce qu'elle contient, ce qu'on y fait pendant un déploiement, et ce qu'on laisse.

## Sommaire

1. Vue d'ensemble
2. Paramètres de publication
3. Configurations
4. Analyses
5. Tableaux de bord personnalisés
6. Monétisation
7. Surveillance
8. Historique des activités
9. Audience
10. Engagement
11. Modération
12. Sécurité
13. Promotion

---

## 1. Vue d'ensemble — `overview`

Nom, accès (Public / Tester le jeu), portée de l'audience (ex. « 16 ans et plus »), date de mise à jour, visites, boutons « Modifier dans Studio », « Voir sur Roblox », « Jouer dans le navigateur ». Le lien « Jouer dans le navigateur » contient le `placeId`.

Déploiement : lecture seule. C'est l'endroit pour confirmer l'état final (accès, audience, date de mise à jour).

## 2. Paramètres de publication

### Gérer l'audience — `manage-audience`

- Jeu non publié : message « Votre jeu n'est pas publié » et rien d'autre. Publier d'abord.
- Bandeau d'état : « <jeu> est accessible aux joueurs de … ».
- Bouton **Gérer l'accès** : fenêtre avec « Tester le jeu » / « Public » et la case « Limiter aux : Testeurs et amis », puis Enregistrer / Annuler.
- Liste **Atteignez plus de joueurs** (pour toucher les moins de 16 ans et plus de régions), chaque ligne « Terminée » ou « Incomplet » :
  - Atteignez 100 joueurs très engagés (compteur affiché, avec une option payante d'examen accéléré)
  - Réglez les frais de publication sur Kids et Select (frais remboursables en Robux)
  - Améliorer les infos sur le jeu
  - Examen de la classification du contenu
  - Vérification de votre identité
  - Activez la vérification en deux étapes

Les montants et seuils affichés bougent : relever ceux de l'écran, ne pas les citer de mémoire. Ne jamais payer.

### Infos sur le jeu — `game-details`

- Nom (50 car.), texte promotionnel, description (1000 car.).
- Genre : Action, Aventure, Éducation, Divertissement, Obby et plateforme, Fête et détente, Puzzles, RPG, Jeux de rôle et simulation avatar, Tireur, Shopping, Simulation, Social, Sports et courses, Stratégie, Survie, Services et autre. Sous-genre selon le genre.
- Après un changement de genre : « Modifications restreintes jusqu'au … ».
- Services API : « Activer l'accès Studio aux services API » (nécessaire pour tester les DataStores dans Studio), « Activer les API de maillages / images ».
- Propriétaire.
- L'icône, la miniature et la vidéo sont héritées du lieu de départ.

### Classification du contenu — `content-rating`

Voir `questionnaire.md`. Onglets « Classifications » (résumé global + tableau IARC par région) et « Activité ». Bouton « Démarrer le questionnaire » (grisé sans nom, description et genre) ou « Modifier ».

## 3. Configurations

| Entrée | Chemin | Contenu | Déploiement |
|---|---|---|---|
| Lieux | `places` | Liste des lieux, bouton Ajouter | Ouvrir le lieu de départ (voir plus bas) |
| Chat | `chat` | Messages rapides : 4 catégories max, 3 à 12 messages par catégorie, chaque message passe par une approbation ; boutons Enregistrer et Publier | Seulement si le jeu en a besoin ; publier = visible des joueurs, demander |
| Matchmaking personnalisé | `matchmaking` | Pondération des signaux | Laisser, sauf demande |
| Permissions | `permissions` | Collaborateurs, ressources, accès, testeurs anticipés. Les permissions individuelles se modifient dans Studio | Si le jeu est sous un groupe : autoriser l'expérience à utiliser les sons et modèles importés sur le compte (onglet Ressources) |
| Config | `configs` | Valeurs du jeu modifiables en direct | Laisser, sauf si le code en lit |
| Expériences | `experiments` | Tests A/B | Laisser |
| Alertes | `alerts` | Jusqu'à 20 alertes, disponibles quand le jeu a du trafic | Laisser |
| Secrets | `secrets` | Clés pour HttpService, chiffrées | L'utilisateur saisit lui-même les valeurs |
| Webhooks | `webhooks` | 5 max | Laisser, sauf demande |
| Gestionnaire de stockage de données | `analytics/data-stores` | DataStores | Lecture ; ne rien supprimer |
| Classements | `leaderboard` | Classements | Selon le jeu |
| Extended services | `extended-services` | Limites de service étendues, sous conditions | Laisser |

### Page d'un lieu — `places/<placeId>/…`

| Entrée | Chemin | Contenu |
|---|---|---|
| Paramètres de base | `configure` | Nom et description. Pour le lieu de départ, ils sont partagés avec l'expérience |
| Icône | `icon` | Importer une image, image auto-générée ou de substitution. Lisible en petit (64×64 sur mobile) |
| Miniatures | `thumbnails` | Onglets Page d'accueil et Page de détails ; personnalisation des miniatures (utile seulement au-delà d'environ 1 000 joueurs par jour) |
| Vidéos | `videos` | Vidéo de présentation |
| Accès | `access` | Nombre maximum de visiteurs par serveur ; remplissage des serveurs (Roblox optimisé / Désactiver / Personnaliser) |
| Historique de la version | `version-history` | Versions, laquelle est publiée, bouton Restaurer (restaurer enregistre l'ancienne version sans la publier) |
| Permissions | `permissions` | Permissions du lieu |

Toute image importée passe par la modération avant d'être visible.

## 4. Analyses

`analytics/retention`, `engagement`, `acquisition`, `audience` (Démographie), `economy`, `funnels`, `journeys`, `explore`.

Déploiement : rien à régler. Après la sortie, c'est là qu'on lit la rétention J1/J7 et l'endroit où les joueurs quittent. Les entonnoirs et l'économie restent vides tant que le jeu n'envoie pas d'événements (`AnalyticsService:LogFunnelStepEvent`, `LogEconomyEvent`) : vérifier que le code le fait.

## 5. Tableaux de bord personnalisés — `analytics/dashboards`

« Tout gérer ». Rien à faire pour une sortie.

## 6. Monétisation — `monetization/…`

| Entrée | Chemin | Contenu | Déploiement |
|---|---|---|---|
| Vue d'ensemble | `overview` | Robux dépensés, taux de conversion, payeurs | Lecture |
| Boutique | `shop` | Boutique standard Roblox : catalogue d'items, essais gratuits, bouton Boutique dans l'expérience | Activer seulement si demandé |
| Tarification gérée | `managed-pricing` | Prix régionaux + optimisation automatique | Change les prix payés par les joueurs : demander avant |
| Produits développeur | `developer-products` | Liste (nom, ID du produit, prix, tarification gérée), Créer | Étape 3 du skill |
| Passes | `passes` | Liste, Créer, essais gratuits | Étape 3 du skill |
| Commissions d'items d'avatar tiers | `avatar-items` | Commissions sur la vente d'items d'avatar en jeu | Laisser |
| Commerce | `commerce` | Vente de produits physiques ; exige 18 ans, identité et e-mail vérifiés, infos d'entreprise, conditions à accepter | À l'utilisateur |
| Annonces | `immersive-ads` | Publicités affichées dans le jeu (vidéo récompensée, immersives), onglets Paramètres et Éligibilité | Laisser, sauf demande |
| Abonnements | `subscriptions` | Abonnements en jeu | Selon le jeu |
| Roblox Plus | `roblox-plus` | Statistiques des abonnés Plus | Lecture |
| Récompenses des créateurs | `creator-rewards` | Récompenses d'engagement et d'audience | Lecture |
| Tokens de création d'avatar | `avatar-creation-tokens` | Création d'avatars en jeu | Laisser |

Formulaires :

- **Créer un Pass** (`passes/create`) : image facultative (jpg, png, bmp), nom (50 car.), description (1000 car.), catégorie. Pas de prix à la création : ouvrir ensuite la fiche du passe pour le mettre en vente et fixer le prix.
- **Créer un Produit Développeur** (`developer-products/create`) : image facultative, nom (50 car.), description (1000 car.), catégorie, prix, « Item à vendre », tarification gérée, prix régionaux. Fiche d'un produit : `developer-products/<productId>/configure`.

Un produit développeur ne se supprime pas, on peut seulement le retirer de la vente.

## 7. Surveillance

`analytics/performance`, `analytics/errors` (Rapport d'erreur), `analytics/crashes`, Clients → `observability/client-sessions`, Serveurs → `observability/server-management`, et l'utilisation des services : `analytics/data-stores`, `memory-stores`, `speech-to-text`, `text-to-speech`, `http-service`, `messaging-service`, `video-service`, `badge-service`, `generative-ai`.

Déploiement : après la publication, regarder **Rapport d'erreur** et **Crashs** dans l'heure qui suit la première session réelle. « Gestion du serveur » permet de redémarrer les serveurs pour pousser une mise à jour : cela déconnecte les joueurs, donc demander.

## 8. Historique des activités — `activity-history`

Journal daté : publications, changements d'accès, d'appareils, de description, invitations. C'est la preuve qu'une action a bien été prise en compte ; le consulter à la fin de chaque déploiement.

## 9. Audience

| Entrée | Chemin | Contenu |
|---|---|---|
| Feedback | `feedback` | Votes et commentaires des joueurs. Lecture |
| Localisation | `localization` | Langue source, langues disponibles, traduction automatique par langue (textes du jeu et produits, infos de l'expérience, images), quotas, traducteurs, tables |
| Paramètres avancés | `advanced-settings` | Âge minimum (Tous / 9+ / 13+ / 18+), régions, appareils (Bureau, Téléphone mobile, Tablette, Console, VR), exclure des recommandations, paiement (gratuit / Robux / devise locale), contrôle d'accès aux lieux (entièrement ouvert / même univers / téléportations serveur sécurisées), serveurs privés |

Déploiement : vérifier la **langue source** (elle doit être celle des textes du code), ajouter les langues prévues, activer la traduction automatique si l'utilisateur la veut (elle consomme un quota). Les noms et descriptions des passes et produits se traduisent ici aussi. Cocher seulement les appareils réellement testés.

## 10. Engagement

| Entrée | Chemin | Contenu | Déploiement |
|---|---|---|---|
| Événements et mises à jour | `events` | Événements programmés et annonces de mise à jour | Créer l'événement de sortie si prévu ; visible des joueurs, demander |
| Liens sociaux | `social-links` | 3 liens max : type, URL (256 car.), titre (70 car.) | Ajouter Discord / TikTok / YouTube donnés par l'utilisateur |
| Notifications | `notifications` | Modèles de notifications d'expérience et leurs statistiques | Créer les modèles que le code envoie ; demander |
| Badges | `associated-items` | Badges de l'expérience | Créer ceux que le code attribue, recopier leurs identifiants |
| Récompenses de parrainage | `referral-reward-details` | Récompenses pour les joueurs qui en amènent d'autres (il faut aussi l'événement côté Studio) | Selon le jeu |
| Service de recommandation | `recommendation-service` | Recommandations de contenu dans le jeu | Laisser |

## 11. Modération — `safety/bans`

Bannir des joueurs et gérer les bannis. Ne jamais bannir sans une demande nommant le joueur.

## 12. Sécurité

| Entrée | Chemin | Contenu |
|---|---|---|
| Vue d'ensemble | `safety/overview` | Signalements d'abus, arrêts de serveurs. Lecture |
| Anti-triche | `safety/anti-cheat` | Répartition des joueurs par niveau de confiance de l'appareil. Lecture |
| Collaborateurs | `safety/collaborators` | Accès effectués, en attente, tentatives. Lecture |
| Problèmes et demandes en appel | `safety/issues-and-appeals` | Actions de modération sur le jeu, appels |

Déploiement : ouvrir **Problèmes et demandes en appel** avant et après. Un problème ouvert (classification contestée, asset refusé) explique souvent une portée bloquée. Un appel est une déclaration faite à Roblox au nom de l'utilisateur : rédiger, montrer, envoyer seulement sur son accord.

## 13. Promotion

« Gestionnaire des annonces publicitaires » : ouvre la régie publicitaire (create.roblox.com/advertise). Toute campagne dépense de l'argent. On peut préparer le ciblage, le budget et les visuels dans un document ; la création et le paiement restent à l'utilisateur.
