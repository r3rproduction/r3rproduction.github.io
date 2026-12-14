# Fame Poker — architecture argent réel préparée, PAPER actif

## État

- Mode actif : PAPER, jetons sans valeur monétaire, aucun freeroll argent réel.
- Argent réel : désactivé par défaut et verrouillé par portes de conformité.
- PayPal : non connecté dans Fame Poker. Aucun secret, ordre, capture, webhook ou payout réel.

## Modules

1. `eligibility` : âge, résidence, géolocalisation, juridiction autorisée, autoexclusion.
2. `kyc-aml` : identité, unicité, source des fonds, surveillance, seuils CANAFE, dossiers.
3. `wallet-ledger` : grand livre double entrée, soldes séparés dépôt/gains/bonus, rapprochement.
4. `payments-paypal` : adaptateur futur seulement après approbation écrite; idempotence, webhook signé, remboursements à la source, rétrofacturations.
5. `fees` : devis avant confirmation, version des taux, brut/frais/net, reçu téléchargeable.
6. `poker-engine` : tables, rake transparent, historique mains, anti-collusion, anti-bot, RNG certifié futur.
7. `responsible-gaming` : limites dépôt/perte/temps/mise, pauses, autoexclusion, aide.
8. `bunker-v4` : identité unique site/appareil, rotation clés, vérification accès, journal d'audit.
9. `admin-compliance` : revues, gels motivés, plaintes, rapports régulateur, audit.

## Flux dépôt futur, après toutes les portes

Joueur vérifié -> juridiction autorisée -> limite disponible -> devis frais -> confirmation explicite -> PayPal approuvé -> webhook signé idempotent -> crédit grand livre -> reçu.

## Flux retrait futur, après toutes les portes

Demande -> KYC à jour -> revue AML/fraude -> même identité/instrument si requis -> devis frais -> approbation -> payout PayPal approuvé -> rapprochement -> reçu.

## Règles non négociables

- Aucun lancement Québec argent réel sans voie légale provinciale confirmée.
- Aucun PayPal sans pré-approbation écrite jeux d'argent.
- Aucun frais caché; taux réels non fixés dans cette préparation.
- Aucun crédit, aucun compte tiers, aucun mineur, aucune personne autoexclue.
- Fonds joueurs séparés, audit et rapprochement quotidiens.
