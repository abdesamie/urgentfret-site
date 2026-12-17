# Actions SEO hors site (à faire manuellement)

Ces actions demandent votre compte Google, votre validation ou des démarches auprès de tiers. Elles ne peuvent pas être automatisées depuis le site.

## 1. Fiche Google Business Profile

- Créez la fiche sur https://business.google.com avec le nom « Logiterranea ».
- Catégorie principale : « Trucking company » (ou « Freight forwarding service »). Catégories secondaires : « Logistics service », « Courier service ».
- Adresse : celle de votre bureau à Tanger. Google envoie un code par courrier ou par téléphone pour valider la fiche.
- Site web : votre domaine réel, une fois publié.
- Horaires, téléphone et WhatsApp : les mêmes que sur le site.
- Photos réelles : bureau, équipe, véhicules partenaires (avec accord), zone de chargement.

Description proposée (FR) :
> Logiterranea identifie rapidement un transporteur disponible pour vos expéditions urgentes entre Tanger et l'Espagne, la France, la Belgique et l'Allemagne. Décrivez votre besoin en ligne ou par WhatsApp : nous vous mettons en relation avec un transporteur vérifié qui prend en charge l'opération.

Description proposée (EN) :
> Logiterranea quickly finds an available carrier for urgent shipments from Tangier to Spain, France, Belgium and Germany. Describe your need online or on WhatsApp: we match you with a vetted carrier who handles the operation.

Description proposée (ES) :
> Logiterranea encuentra rápidamente un transportista disponible para envíos urgentes desde Tánger a España, Francia, Bélgica y Alemania. Describa su necesidad en línea o por WhatsApp: le asignamos un transportista verificado que gestiona la operación.

## 2. Avis clients

- Demandez un avis aux cinq premiers clients, par WhatsApp, juste après une livraison réussie.
- Répondez à chaque avis, positif ou négatif, dans la journée.

## 3. Publications

- Publiez une mise à jour par semaine dans la fiche (offre, trajet, conseil). Les liens vers les guides du site sont utiles.

## 4. Annuaires professionnels

Inscrivez l'entreprise dans les annuaires suivants, en utilisant partout exactement le même nom, la même adresse et le même numéro :
- Annuaires marocains : Pages Jaunes Maroc, Kerix et annuaires de la Chambre de commerce de Tanger (si disponibles).
- Annuaires B2B européens : Europages et équivalents espagnols ou français.
- Annuaires de logistique et de transport (vérifiez l'éventuel coût d'inscription avant de vous engager).

Vérifiez à chaque fois que le lien est en `dofollow` si possible, et que l'annuaire est actif.

## 5. Liens depuis des partenaires

- Demandez à chaque transporteur partenaire de mentionner Logiterranea sur son site ou sur son profil d'entreprise, avec un lien vers le site.
- Proposez un court article invité ou une fiche partenaire réciproque.

## 6. Contrôles après publication

- Ajoutez le site à Google Search Console, puis soumettez `sitemap.xml`.
- Vérifiez que les pages s'indexent (commande `site:votredomaine.com` dans Google).
- Mesurez chaque mois : impressions, clics, demandes reçues via le formulaire et les pages les plus consultées.

## 7. Google Search Console (après passage au domaine réel)

1. Ouvrez https://search.google.com/search-console et ajoutez votre domaine (propriété « Domaine », validée par DNS).
2. Dans le menu « Sitemaps », soumettez `https://votredomaine/sitemap.xml`.
3. Retirez le `noindex` des pages (fr, en, es, index, trajets, guides) et des pages légales, puis relancez `python3 build/build_site.py` après avoir modifié `NOINDEX = False` dans `build/build_site.py`.
4. Utilisez « Inspection d'URL » sur l'accueil pour demander une indexation.
5. Vérifiez la couverture après 2 à 4 semaines : erreurs, pages exclues, pages indexées.
