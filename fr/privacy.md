# Politique de confidentialité de 熟塾·灵

> Il s'agit d'une traduction de courtoisie. En cas de divergence, la version chinoise prévaut.

**Date d'entrée en vigueur : 14 décembre 2026 | Version 1.1**

> Exploitant : Renpeng Gao (高仁鹏), développeur individuel
> E-mail de contact : support@evokeself.com

La présente politique s'applique à la famille d'applications Shushu sur iOS / iPadOS : « 熟塾·专业版 » (`com.shushu.learn`), « 熟塾·灵 » (`com.shushu.cn.soul.learn`) et « Shushu Soul » internationale (`com.shushu.soul.learn`).

## I. En une phrase

**Vos données d'apprentissage sont, par défaut, stockées uniquement sur votre appareil.** Ce n'est que lorsque vous vous connectez et utilisez l'IA dans le cloud que le contenu de la conversation en cours est transmis au fournisseur de modèles aux fins de génération d'une réponse ; nous ne conservons pas le contenu des conversations.

## II. Quelles informations nous traitons

| Catégorie | Contenu précis | Finalité | Quitte l'appareil |
|---|---|---|---|
| Données d'apprentissage | Compétences, cartes, historique de révision, erreurs, statistiques | Fournir les fonctions d'apprentissage et de révision | Non par défaut ; après activation de la synchronisation iCloud, stockées dans votre base privée iCloud personnelle |
| Contenu des conversations | Les textes et images que vous saisissez dans la conversation, ainsi que les extraits d'historique nécessaires à la compréhension du contexte | Générer des réponses, créer automatiquement des cartes | Uniquement lorsque vous vous connectez et utilisez l'IA dans le cloud, transmis au fournisseur de modèles ; une copie est conservée en local |
| Identifiant de compte | L'identifiant anonyme d'utilisateur renvoyé par la connexion Apple (sub), l'e-mail et le nom que vous avez accepté de partager dans la fenêtre de connexion Apple, ainsi qu'un pseudonyme facultatif | Connexion, reconnaissance entre appareils, restauration des achats | Oui, stockés sur nos serveurs |
| Abonnement et points | Identifiant de transaction, statut de l'abonnement, solde de points | Fournir les avantages Pro et la facturation | Oui, stockés sur nos serveurs ; le paiement est traité par Apple et nous **n'avons pas accès** aux informations de votre carte de paiement |
| Autorisations de l'appareil | Notifications, microphone, appareil photo, photothèque, fichiers | Rappels, saisie vocale, prise de photos / import de documents | Lues à la demande et uniquement après votre autorisation ; la photothèque d'origine n'est pas téléversée |

**Nous ne collectons pas** : la localisation précise, les contacts, le calendrier, les données de santé, l'identifiant publicitaire (IDFA), les informations biométriques. La version actuelle **n'intègre aucun SDK publicitaire**.

## III. Comment l'IA dans le cloud traite vos conversations

1. Lorsque vous envoyez un message, l'App transmet **votre saisie** ainsi que le contexte nécessaire à notre serveur ;
2. Le serveur les relaie, accompagnés des identifiants du modèle, au fournisseur de modèles (actuellement **DeepSeek 深度求索**, dont les serveurs sont situés en Chine continentale), qui génère la réponse ;
3. Une fois la réponse renvoyée, le serveur **ne l'écrit pas dans la base de données et ne conserve pas le contenu de la conversation** ; il enregistre uniquement les compteurs d'usage nécessaires (pour la déduction de points et la limitation de débit) ;
4. Le fournisseur de modèles traite les contenus qu'il reçoit conformément à sa propre politique de confidentialité ; nous ne pouvons pas contrôler sa durée de conservation, mais nous ne lui communiquons pas votre identifiant de compte.

Si vous ne souhaitez pas que le contenu quitte votre appareil, vous pouvez : ne pas vous connecter, ou utiliser le petit modèle local / le mode tuteur hors ligne ; dans ce cas, la conversation se déroule entièrement sur l'appareil.

## IV. Synchronisation iCloud (facultative, avantage Pro)

Une fois activée, les cartes, l'historique de révision et le profil de l'âme sont écrits dans **la base de données privée de votre propre compte iCloud** (CloudKit), hébergée par Apple, à laquelle nous n'avons pas accès. En Chine continentale, iCloud est exploité par Guizhou Cloud (云上贵州). Une fois la synchronisation désactivée, les données ne sont conservées que sur l'appareil.

## V. Durées de conservation

- Données locales : jusqu'à la suppression de l'App ou leur effacement manuel ;
- Données de compte sur le serveur : jusqu'à la suppression de votre compte ; supprimées ou anonymisées dans les 30 jours suivant la suppression ;
- Compteurs d'usage : conservés 12 mois pour la réconciliation et la prévention des risques.

## VI. Mineurs

- Ce produit s'adresse aux apprenants de 12 ans et plus ; les utilisateurs de moins de 14 ans doivent l'utiliser sous la supervision d'un tuteur ;
- L'interface « 熟塾·指导 » (version encadrant) est destinée aux parents et aux enseignants ; l'interface élève ne comporte ni conversation ouverte ni fonction sociale ;
- Nous ne collectons pas activement le nom réel, l'établissement scolaire ou l'adresse des mineurs. Les tuteurs peuvent nous contacter pour supprimer les données concernées.

## VII. Vos droits

| Droit | Comment procéder |
|---|---|
| Consultation / rectification | Dans l'App, « Réglages → 元灵与元力 → Mes informations » pour consulter et modifier les souvenirs factuels |
| Export | Réglages → Données et confidentialité → Exporter (JSON) |
| Suppression des données locales | Réglages → Données et confidentialité → Effacer, ou suppression de l'App |
| Suppression du compte | Réglages → Compte et abonnement → Supprimer le compte (suppression du compte côté serveur + révocation de l'autorisation Apple ; les données d'apprentissage locales sont conservées et il vous appartient de décider de les effacer) |
| Réclamation | Envoi d'un e-mail à l'adresse de contact ci-dessus ; nous répondons sous 15 jours ouvrés |

## VIII. Sécurité

- Les transmissions utilisent HTTPS/TLS ;
- Les identifiants cryptographiques côté serveur (clés de modèle) sont stockés chiffrés en AES-256-GCM ;
- L'accès à la base de données est soumis à autorisation et les opérations d'exploitation sont tracées ;
- En cas d'incident de sécurité des données, nous vous en informerons et le signalerons aux autorités de réglementation, conformément à la loi.

## IX. Mise à jour de la politique

Les modifications importantes sont signalées par une fenêtre de dialogue dans l'App et la date d'entrée en vigueur est mise à jour sur la présente page. La poursuite de l'utilisation vaut acceptation de la politique mise à jour.

## X. Nous contacter

- E-mail : support@evokeself.com
