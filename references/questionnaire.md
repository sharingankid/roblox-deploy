# Classification du contenu : le questionnaire

Relevé le 23 déc. 2026. Page : `…/experiences/<universeId>/content-rating`. Aide officielle : https://create.roblox.com/docs/production/promotion/content-maturity

## Avant de commencer

- Le jeu doit avoir un nom, une description et un genre (Infos sur le jeu). Sinon le bouton est grisé et un bandeau « Ajouter un nom, une description et un genre » s'affiche.
- On répond sur ce que le **créateur** a mis dans le jeu : pas sur les avatars des joueurs, leurs emotes ni leur chat.
- On répond pour le contenu **le plus fort** du jeu, même s'il est rare ou tardif (un boss sanglant au niveau 40 compte).
- La publicité affichée dans le jeu ne compte pas.
- Les réponses peuvent être modifiées et renvoyées à tout moment (bouton Modifier). « Annuler » quitte sans rien changer.

## Les 4 étapes

### 1. Type d'application

« Jeu », « Social ou Communication », « Tous les autres types d'applications ». Sur Roblox, toujours **Jeu** : les deux autres ne sont pas pris en charge.

### 2. Questions de l'IARC (9 sections)

Chaque section commence par un Oui/Non. Un Oui ouvre des sous-questions. Le panneau « Conseils Roblox » à droite explique chaque section : le lire, il fait foi.

| Section | Question d'entrée | Où chercher dans le jeu |
|---|---|---|
| Violence, sang ou images sanglantes | Allusions ou représentations de violence, de sang, y compris subie par le personnage du joueur | Armes, dégâts, `Humanoid:TakeDamage`, ennemis, PvP, mises à mort, particules rouges |
| Peur | Images ou sons effrayants ou terrifiants | Jumpscares, ambiance horreur, sons, monstres |
| Sexualité, aguichage ou jeux de rencontres | Sexualité, tenues légères, nudité, rencontres | Tenues des PNJ, mécaniques de couple |
| Thèmes liés au jeu d'argent | Jeux d'argent réels ou simulés, casino, thème | Roues, machines à sous, paris, même décoratifs |
| Langue | Propos potentiellement choquants | Textes, dialogues, doublages écrits par le créateur |
| Substances réglementées | Drogue, alcool, tabac, ou leur consommation | Bars, bouteilles, cigarettes, potions présentées comme de l'alcool |
| Humour grossier | Rots, pets, vomi à but comique | Sons, animations, objets |
| Achats numériques | Achat ou vente de biens numériques, récompenses en argent, play-to-earn, NFT | Passes, produits développeur, **récompenses aléatoires payantes** |
| Divers | Communication entre joueurs ; partage de position réelle ; symboles nazis ; identité nationale coréenne ; apologie du terrorisme ; descriptions réalistes d'actes criminels | Chat texte ou vocal activé, contenu de la carte |

Sous-questions de la **violence** (repères donnés par Roblox) :

- **Contre qui** : les avatars Roblox standard comptent comme humains ou humanoïdes ; animaux, robots, créatures comptent comme non-humains. Si les deux existent, cocher les deux.
- **Cadre** : « fantastique » = monde imaginaire (galaxie, royaume) ; « réaliste » = monde qui ressemble au nôtre (une rue, une ville).
- **Style** : « enfantin » = 3D lumineuse et colorée ; « pixélisé » = rétro ou arcade ; répondre Non si le rendu cherche le réalisme.
- **Réaction des personnages** : réaliste ou non.
- **Fréquence et caméra** : avec la caméra par défaut de Roblox, cocher à la fois « souvent d'un point de vue éloigné » et « rarement en gros plan ». Vue subjective verrouillée : « souvent et de près ».
- **Sang** : étincelles, effets d'impact et flashs d'écran ne sont pas du sang ; des particules rouges au contact en sont.

**Peur** : effrayant ou horrifiant, et la fréquence (pas souvent, souvent, très souvent).

**Achats numériques** : dès que le jeu vend un passe ou un produit, c'est **Oui**. Préciser s'il y a des récompenses aléatoires payantes. Les récompenses convertibles en argent et les NFT ne sont pas acceptés sur Roblox.

**Divers** : si le chat texte par défaut de Roblox est actif, les joueurs communiquent : **Oui**, puis les questions sur le blocage, le signalement et la modération du chat (assurés par Roblox avec TextChatService). Le partage de la position physique réelle n'est pas autorisé.

Un Oui sur un contenu interdit (sexualité explicite, symboles nazis, apologie du terrorisme…) ne se « passe » pas : il faut retirer le contenu du jeu, puis répondre.

### 3. Questions de Roblox (7 sections, en anglais dans l'interface)

| Section | Question | Effet d'un Oui |
|---|---|---|
| Social Hangout | Le thème principal est-il de discuter avec d'autres joueurs (hangout, vibe game) ? Un jeu de rôle central n'en est pas un. Un titre ou une description qui parle de hangout classe le jeu comme tel | 16 ans et plus ; avec espaces privés : 18 ans vérifiés |
| Free-form User Creation | Les joueurs peuvent-ils créer des images ou assets visibles des autres (dessin libre, peinture, texte libre sur une surface, grille de pixels) ? Assembler des pièces 3D ou un texte passé par le chat modéré ne compte pas | 16 ans et plus |
| Sensitive Issues | Le thème principal est-il un sujet social, politique ou religieux clivant ? Des armes dans un FPS ne comptent pas | 16 ans et plus, hors recommandations sauf âge vérifié |
| Cross-Experience Content | Le jeu montre-t-il du contenu capturé dans d'autres expériences ? | 13 ans et plus |
| AI Interaction | Les joueurs interagissent-ils avec une IA générative (texte, voix, image, 3D) ? Un jeu seulement développé avec de l'IA ne compte pas | Puis « limitée » ou « étendue » ; étendue : 18 ans vérifiés |
| Media Sharing | Les joueurs partagent-ils des médias de leur partie visibles des autres ? | 16 ans et plus |
| Continuous Media Feed and Autoplay | Flux à chargement continu ou lecture automatique comme contenu principal ? Une musique de fond ne compte pas | Doit être déclaré |

### 4. Aperçu

Montre la note de maturité en attente, les descripteurs, les notes IARC par région et les régions où le jeu deviendrait indisponible. C'est là qu'on compare avec ce qui a été annoncé à l'utilisateur. Si ça diffère, revenir en arrière (bouton Retour) et comprendre pourquoi avant d'envoyer.

## Notes et audience

| Note Roblox | Audience par défaut |
|---|---|
| Minimal | Roblox Kids (5–8 ans) et Select (9–15 ans), sous réserve des conditions de publication Kids et Select |
| Mild | Comme Minimal |
| Moderate | Select (9–15 ans) et Roblox standard (16 ans et plus) |
| Content May Vary | 16 ans et plus, âge contrôlé |
| Restricted | 18 ans et plus, âge vérifié ; questionnaire en version 18+ |

Un jeu neuf n'est d'abord montré qu'aux 16 ans et plus : la note seule ne suffit pas, il faut aussi remplir la liste « Atteignez plus de joueurs » de Gérer l'audience. Pour les jeux admis dans Kids et Select, ce sont les évaluateurs de Roblox qui remplissent le questionnaire IARC ; le créateur relit les notes par région et clique sur Accepter.

## Tableau à montrer avant d'envoyer

```
Classification du contenu — <jeu>

| Section | Réponse | Preuve dans le jeu |
|---|---|---|
| Type d'application | Jeu | — |
| Violence | Oui : contre humanoïdes, cadre réaliste, style non enfantin, souvent et de près, pas de sang | src/server/Weapons.luau ; caméra verrouillée en vue subjective |
| Peur | Non | aucun élément |
| … | … | … |
| Achats numériques | Oui, sans récompense aléatoire | 6 passes, 3 produits (monetization.json) |
| Communication entre joueurs | Oui | TextChatService par défaut |
| Social Hangout … Autoplay | Non ×7 | — |

Note attendue : <…> → audience : <…>
Incertain : <questions où le jeu est à la limite, avec les deux lectures>
```

Quand une réponse est à la limite, prendre la lecture la plus prudente (celle qui déclare le contenu), le dire dans « Incertain » et laisser l'utilisateur trancher. Déclarer un peu trop coûte une tranche d'âge ; déclarer trop peu coûte une action de modération.

## Si la classification en place ne colle pas au jeu

Cas vu en pratique : un jeu de tir classé « Minimum » parce que « Violence : Non » avait été coché. Roblox relit les jeux et compare. En cas d'écart : message privé, retour sur la page Classification, action de modération, note remplacée ou retirée, et sanction sur le jeu ou le compte si ça se répète. Un jeu sans note valide voit sa jouabilité restreinte pour tout le monde.

Conduite : le dire tout de suite à l'utilisateur, montrer le tableau corrigé et ce que la nouvelle note change pour l'audience, puis renvoyer le questionnaire sur son accord. Les appels passent par Sécurité → Problèmes et demandes en appel.
