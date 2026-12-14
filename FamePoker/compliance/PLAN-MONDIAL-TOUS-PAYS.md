# Fame Poker — plan mondial tous pays, langues et devises

Date de préparation : 2026-12-14 (America/Toronto)
Mode : **PAPER seulement**. Aucun lancement réel, dépôt, retrait, compte PayPal connecté ou secret.

## Principe directeur

« Mondial » ne veut pas dire « ouvert partout ». Le produit est conçu pour toutes les langues et devises, mais l'argent réel ne peut s'ouvrir que **juridiction par juridiction**, après licence locale ou entente provinciale/étatique applicable, approbation écrite du processeur de paiement pour cette juridiction, KYC/AML, fonds joueurs séparés, certification RNG/sécurité, jeu responsable et approbation finale écrite de Steve. Toute juridiction non approuvée reste bloquée par défaut (fail-closed).

## Vagues de déploiement proposées

1. **Vague 0 — PAPER mondial** : interface multilingue, devises d'affichage, tables fictives, aucun argent, aucune promesse de gain, blocage des inscriptions argent réel partout.
2. **Vague 1 — première juridiction licenciée** : choisir une seule juridiction pilote après avis juridique; licence locale; PayPal pré-approuvé par écrit pour cette juridiction; géoblocage démontré; limites, autoexclusion, KYC/AML, taxes et rapports locaux.
3. **Vague 2 — expansion régionale** : ajouter une juridiction à la fois, chacune avec sa licence, sa langue officielle, sa devise, son âge légal, ses limites, ses taxes et son approbation paiement.
4. **Vague 3 — mondial contrôlé** : catalogue de juridictions approuvées seulement; tout le reste demeure bloqué, y compris pays illégaux, sanctionnés, sans licence disponible ou sans processeur approuvé.

## Matrice pays

Fichier machine : `matrice-pays-mondiale.json`.
Statuts possibles : `blocked_default`, `blocked_sanctioned_or_illegal`, `licence_required`, `pilot_candidate_legal_review`, `approved_real_money` (aucun pays dans ce statut à ce jour).
Chaque ligne doit contenir : code ISO, juridiction, statut, régulateur/voie à valider, âge légal à confirmer, langues, devises, PayPal (pré-approbation requise), géoblocage, KYC/AML, taxes, prochaine porte.
La matrice livrée couvre les juridictions pilotes et les blocages critiques; l'extension à tous les pays se fait par génération ISO 3166 avec statut `blocked_default` tant qu'une revue juridique locale n'a pas statué.

## Langues

- Architecture i18n par clés, aucune chaîne codée en dur; formats locaux dates/nombres/devises (Intl), RTL supporté.
- Vague 0 : français, anglais, espagnol, portugais, allemand, italien, néerlandais, suédois, finnois, polonais, japonais, coréen, chinois simplifié, arabe, hindi.
- Conditions, jeu responsable, limites et autoexclusion traduits et validés juridiquement dans la langue officielle de chaque juridiction ouverte; la traduction automatique seule ne suffit pas pour les textes réglementés.

## Devises

- Comptes joueurs en devise locale approuvée seulement; grand livre en unités mineures entières, jamais en flottants.
- Devises candidates vague 0 (affichage PAPER) : CAD, USD, EUR, GBP, CHF, SEK, NOK, DKK, PLN, JPY, AUD, NZD, BRL, MXN, ZAR, INR.
- Conversion : taux source datée, marge et frais affichés avant confirmation; devis brut/frais/net obligatoire pour dépôts et retraits; aucune devise crypto pour l'argent réel sans revue séparée.
- Retrait vers la même identité et, sauf règle locale contraire, la même méthode que le dépôt.

## Blocages obligatoires

- Pays/régions sanctionnés ou illégaux pour le poker argent réel : blocage géolocalisation + résidence + nationalité selon règle locale; VPN/proxy détectés = refus ou revue renforcée.
- PayPal : pré-approbation écrite obligatoire pour le poker, seulement là où l'activité est permise; démonstration du blocage des juridictions illégales et des États-Unis sauf approbation explicite applicable. Source : politique d'utilisation acceptable PayPal et aide PayPal sur les jeux d'argent (voir sources).
- Québec : bloqué pour l'argent réel privé tant qu'aucune voie provinciale écrite n'est confirmée.
- Mineurs, autoexclus, personnes sanctionnées (listes OFAC/UE/ONU/Canada), comptes multiples et collusion : refus/blocage.

## Licences locales à évaluer (aucune détenue)

- Ontario : AGCO + iGaming Ontario.
- Grande-Bretagne : Gambling Commission, licence remote casino incluant le poker.
- Malte : MGA, licence B2C Type 3 (poker pair-à-pair).
- Autres États UE/EEE : licence nationale par pays, pas de passeport européen pour les jeux.
- États-Unis : État par État seulement, jamais fédéral unique; PayPal restreint sauf approbation explicite.
- Bases internationales (Curaçao, Gibraltar, Île de Man, Kahnawake) : à évaluer juridiquement; une licence de base ne remplace pas la licence du pays du joueur quand celle-ci est exigée.

## Portes avant tout argent réel, par juridiction

1. Avis juridique local écrit.
2. Licence ou entente locale obtenue et vérifiable au registre du régulateur.
3. Pré-approbation PayPal écrite nommant la juridiction et le produit poker.
4. KYC/AML, sanctions, PEP, seuils de déclaration locaux.
5. Fonds joueurs séparés, rapprochement quotidien, audits.
6. RNG, anti-collusion, sécurité et Protocol Bunker v4 certifiés/testés.
7. Jeu responsable : limites, pauses, autoexclusion locale et registres nationaux quand ils existent.
8. Taxes, rapports régulateur, conservation des données et vie privée locale.
9. Conditions, frais, rake, délais de retrait publiés dans la langue officielle.
10. Approbation finale écrite de Steve pour cette juridiction précise.

## Sources consultées le 2026-12-14

- PayPal, Acceptable Use Policy : https://www.paypal.com/ca/smarthelp/article/faq915 (aide PayPal jeux d'argent : pré-approbation, blocage juridictions illégales/États-Unis).
- Guides de licences poker (planification, pas avis juridique) : https://creatiosoft.com/poker-licensing-guide et https://bankinglicensing.com/guides/online-gaming-licences/
- Sanctions OFAC (synthèses à revérifier aux sources officielles avant lancement) : https://www.kybcompliance.org/ofac/sanctioned-countries/

Ce plan est une préparation technique et de conformité, pas un avis juridique.
