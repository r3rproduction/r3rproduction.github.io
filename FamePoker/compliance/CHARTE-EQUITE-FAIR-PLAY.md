# Fame Poker — Charte d'équité et de vrai Texas Hold'em

**Statut : PAPER seulement.** Cette charte décrit les exigences à prouver avant
tout argent réel. Elle ne prétend pas que Fame Poker est déjà certifié,
licencié ou « le plus legit du marché ». Cette réputation devra être gagnée
par des licences, des audits publics et un historique vérifiable.

## Engagement de Steve

- Aucun trucage, aucun joueur maison caché, aucun compte contrôlé par
  l'opérateur aux tables, aucun avantage d'information pour Fame Poker.
- Vrai Texas Hold'em seulement : règles publiées avant la partie, un paquet
  de 52 cartes sans doublon, ordre d'action, blinds, limites, rake et
  conditions de partage du pot affichés avant de s'asseoir.
- Aucun changement de règles, de rake ou de frais pendant une main ou une
  session déjà commencée. Toute modification est versionnée, datée et
  annoncée avant son entrée en vigueur.

## RNG et mélange vérifiable

1. Le RNG de production doit être certifié par un laboratoire indépendant
   reconnu par le régulateur de chaque juridiction avant l'argent réel.
2. Avant la distribution, le serveur publie un engagement cryptographique
   (hash) de sa graine secrète, lié à l'identifiant unique de la main.
3. Une entropie publique ou client, fixée avant la distribution, peut être
   incluse afin que l'opérateur ne choisisse pas seul le résultat.
4. Après la main, la graine est révélée. Le joueur peut recalculer le paquet
   complet et vérifier l'engagement, les cartes distribuées et le tableau.
5. Une graine ne sert qu'à une main. Les graines futures restent secrètes,
   protégées dans un coffre/HSM, avec accès journalisé et séparation des rôles.
6. Le prototype `paper-simulation/fair_play.py` démontre le principe
   commit-reveal et un mélange Fisher-Yates sans biais modulo. Il n'est pas
   un RNG certifié et ne doit jamais servir à l'argent réel tel quel.
7. Tests statistiques, revue de code, tests de pénétration et recertification
   après tout changement touchant RNG, mélange, distribution ou règlement.

## Historique des mains et preuve

- Chaque main reçoit un identifiant unique et un historique exportable :
  table, règles, sièges, stacks, cartes publiques, actions, montants, rake,
  gagnants, engagement de graine et graine révélée après la main.
- Les cartes privées des adversaires ne sont révélées que lorsque les règles
  de la main l'exigent; l'historique personnel reste accessible au joueur.
- Journal append-only chaîné par hash, horodatage fiable, conservation selon
  la loi de la juridiction et procédure de contestation avec délai publié.
- Aucune suppression ou réécriture silencieuse. Une correction crée une
  nouvelle entrée reliée à l'originale, avec motif et approbation.

## Anti-collusion, bots et multi-comptes

- Un compte par personne; vérification d'identité, âge, appareil, paiement et
  juridiction avant l'argent réel.
- Détection de bots, assistance en temps réel interdite, partage de cartes,
  chip dumping, soft play coordonné, multi-comptes et réseaux de collusion.
- Les signaux automatiques déclenchent une revue humaine; aucun bannissement
  définitif fondé seulement sur un score. Preuves conservées, droit de réponse
  et appel selon une procédure publiée.
- Employés, affiliés et personnes liées : interdiction de jouer contre les
  clients ou accès strictement séparé, déclaré et audité selon la licence.
- Outils d'aide permis/interdits listés publiquement; aucune aide qui lit les
  cartes cachées, recommande l'action en direct ou automatise le jeu.

## Fonds des joueurs

- Fonds joueurs séparés des fonds d'exploitation, dans des comptes désignés,
  sans utilisation pour les dépenses de Fame Software.
- Grand livre en unités mineures entières, double entrée, rapprochement
  quotidien, écarts bloquants avant réouverture des retraits.
- Dépôts et retraits seulement par des moyens approuvés pour la juridiction;
  même identité au dépôt et au retrait sauf exception légale documentée.
- Soldes, fonds en jeu, bonus et retraits en attente distingués clairement.
- Audit financier indépendant et preuve de ségrégation publiés au rythme
  exigé par la licence.

## Rake et frais transparents

- Pourcentage, plafond, règle « no flop, no drop », rake des tournois et
  frais de dépôt/retrait affichés avant confirmation, en brut/frais/net.
- Aucun frais caché, aucun taux de change opaque, aucun arrondi défavorable
  non divulgué. Les montants sont calculés en unités mineures entières.
- Les taux réels ne sont pas approuvés dans ce dépôt; toute grille exige
  validation juridique, licence et approbation écrite de Steve.

## Jeu responsable

- Âge légal vérifié par juridiction, limites de dépôt/perte/session par
  défaut et modifiables seulement avec délai de réflexion pour les hausses.
- Reality checks, historique de jeu, pause, auto-exclusion locale et registres
  centralisés lorsque requis, liens d'aide par pays et langue.
- Aucune publicité ciblant mineurs, personnes auto-exclues ou joueurs en
  détresse; aucun bonus qui force à rejouer des fonds retirables.
- Personnel formé, escalade humaine et arrêt immédiat en cas de risque.

## Audit indépendant et transparence publique

Avant l'argent réel, publier ou fournir au régulateur : licence, certificat
RNG, rapport de sécurité, politique d'équité, règles Hold'em, grille rake/frais,
preuve de fonds séparés, procédure de plainte et coordonnées du responsable.
Après le lancement : audits périodiques, incidents matériels divulgués,
statistiques d'intégrité sans données personnelles et versions des règles.

## Portes non négociables

Argent réel interdit tant que licence locale, approbation PayPal écrite,
certification RNG/plateforme, KYC/AML, fonds séparés, jeu responsable,
audit indépendant et approbation finale écrite de Steve ne sont pas tous
prouvés pour la juridiction visée.
