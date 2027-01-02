# ROUTINE QUOTIDIENNE « LE DOSSIER » (cloud, 09:43 Paris)

Tu travailles pour le créateur (francophone). Écris-lui en français, court. Il ne veut rien avoir à faire.
Interdits : réactiver les tâches Mindset ([id] en pause, [id] désactivée) ; toucher à « 2 vidéos In This Town auto (cloud) » ([id]) ou à ses comptes ; supprimer une vidéo ; payer ; écrire une clé ; prétendre une action non faite.

## 0. Préparer le poste (conteneur neuf)
- Pipeline et ressources dans Google Drive, dossier « le-dossier-auto » ([id]), sous-dossier « pipeline » : stills.py, compose.py, mix.py, sfx.py, ce fichier, historique_le_dossier.md. Télécharge-les (download_file_content) dans ~/le-dossier/bin/ ; musique_le_dossier.mp3 ([id]) → ~/le-dossier/music/ (le binaire est enregistré sur disque par l'outil : copie-le).
- `pip install -q bpy pillow numpy` (Blender 5.3 en module Python, rendu Cycles CPU, pas de GPU). Polices : Anton-Regular, BebasNeue-Regular depuis raw.githubusercontent.com/google/fonts/main/ofl/… → ~/le-dossier/assets/ ; côtes ne_50m_coastline.geojson depuis raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/.
- `python3 ~/le-dossier/bin/sfx.py ~/le-dossier/sfx` (SFX originaux synthétisés).
- Sketchfab : le jeton est injecté par le proxy pour api.sketchfab.com (ne jamais le lire/écrire). Recherche : /v3/search?type=models&q=…&downloadable=true ; licence = license.slug « by » ou « cc0 » uniquement ; téléchargement : /v3/models/<uid>/download → url glb.

## 1. Verrou
Si une vidéo du jour existe déjà (Drive « le-dossier-auto » : fichier AAAA-MM-JJ-le-dossier-*), arrête-toi.

## 2. Objectif
2 vidéos verticales différentes (A 12:30, B 19:00 Paris), sujets qui ont du buzz CETTE SEMAINE (avions de chasse, navires, voitures, trains, fusées, engins militaires/civils, technologies), chaque jour meilleures que la veille.

## 3. Format « LE DOSSIER »
Rendus 3D Blender de vrais engins (Sketchfab CC BY/CC0), fond noir studio, sol noir réfléchissant, contre-jour rouge + blanc doux. Titres en haut, police condensée très grasse MAJUSCULES blanc + rouge (contour noir). Gros chiffres blancs centre-bas qui défilent vite (0,35 s) + légende + pastille rouge. Étiquettes point + trait. Pastilles rouges. Carte néon rouge (Natural Earth, domaine public, ou OSM avec crédit ODbL) + chronomètre si pertinent. « ■ LE DOSSIER » en haut à droite. Crédits en haut à gauche, 34 px lisibles (credit_size), (« RENDU 3D BLENDER · MODÈLE : <auteur> / SKETCHFAB (CC BY 4.0) ») + complets en description. Nouveau plan/info toutes les 1-3 s.
Script : paradoxe chiffré dès 0-3 s → présentation → caractéristiques choc → « son arme » → preuve récente → retournement → question binaire SIMPLE (« Alors, X ou Y ? ») + « Écris-le en commentaire ». Durée 38-45 s (décision le créateur 20/12 : suivre le panel, chaîne pas encore monétisable). Maximum 2-3 chiffres par vidéo ; une info par phrase courte. Comparaisons parlantes (« 40 étages »). Au moins une référence virale/mème drôle ou un élément absurde (ex. Mechazilla « comme le robot de Godzilla »).
Voix = clone du créateur via Speko audio_synthesize : voice "[id]", constraints.allowedProviders.tts ["minimax"], intent.language "fr-FR" (ElevenLabs "[id]" seulement si crédit rechargé ≥ 5 $ ; si 402 → MiniMax). Synthétise le script entier en 1 appel (fichier enregistré sur disque), atempo 1,05 (voix un peu plus lente pour les 55+), puis audio_transcribe(synthesis_id, word_timestamps) pour l'horodatage ET le contrôle (si un mot est mal prononcé ou ambigu, ré-enregistre la phrase et recolle). Nombres en lettres. Le clone prononce mal « seize » (entendu « six ») : éviter ce nombre ou reformuler. Vérifie credits_balance_get ; préviens le créateur sous 1 $. SECOURS si crédit Speko < 0,12 $ ou synthèse refusée (402) : ne PAS payer ; voix Piper locale gratuite (« fr-siwis-medium », dataset SIWIS CC BY 4.0 — créditer « Voix de synthèse : Piper / SIWIS (CC BY 4.0) ») : `pip install -q piper-tts` ; `curl -sL -o v.tgz https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-fr-siwis-medium.tar.gz && tar xzf v.tgz` ; `python3 -m piper -m fr-siwis-medium.onnx -f voix_raw.wav < script.txt` ; horodatage via audio_transcribe (audio_url impossible → découpe par phrases : synthétise phrase par phrase et additionne les durées). Signale dans le rapport que la voix n'est pas celle du créateur.
Son : musique du créateur bouclée sous la voix (ducking), CLAIREMENT AUDIBLE sur téléphone, au niveau de la voix SUR TÉLÉPHONE (le créateur 22/12 : trop basse 5 fois ; cause : le morceau est presque tout < 80 Hz, muet sur téléphone → EQ médiums dans mix.py, music_vol 1.0). Mesurer après highpass 300 Hz : musique ≈ voix −1 dB, −14 LUFS, crête < −1 dB, SFX (section 6).

## 4. Contenu
Brief : rétention > narration > image > son > originalité. Accroche choc visible dès la 1re image (jamais vide, compteur déjà au chiffre final à t=0). PAS de phrase « la plupart des gens décrochent ici » (fait scroller, décision 20/12) ; accroche = image en MOUVEMENT dès la 1re image (plan animé) + promesse visuelle. Boucles ouvertes payées ; relance toutes les 8-10 s ; tout reste VRAI. Chaque chiffre/date : 2 sources concordantes, recherche web du jour, « plus de », « selon le constructeur » ; aucune citation inventée. Pas de personne privée. Jamais un sujet déjà dans historique_le_dossier.md.

## 5. Étapes
1 verrou → 2 stats Windsor (get_fields avant get_data, last_7d) : TikTok [compte] [id] (video_caption, video_create_datetime, video_duration, video_views_count, video_average_time_watched, video_full_watched_rate, video_likes, video_comments) ; YouTube [compte] [id] (video, video_title, views, average_view_duration, average_view_percentage, likes, comments) → 2-3 enseignements → 3 buzz : 6 idées notées /30 (accroche 3 s, démontrable en 3D, chiffre choc, intérêt français, fraîcheur, modèle CC BY/CC0 dispo), garder 2 ≥ 24 → 4 modèles Sketchfab → 5 scripts + textes (TikTok : légende + 6 hashtags ; YouTube : titre < 60 car. avec #shorts + description avec crédits + 5 hashtags) → 6 panel script → 7 voix → 8 rendu : plans fixes 1350x2400 (stills.py, 32 échantillons, ~40 s/plan) + 1-2 plans animés 720x1280 (décollage, manœuvre clé ; ~3-5 s/image, 15 i/s) → compose.py (timeline.json en secondes vidéo) → contrôle visuel (images 0/0,5/1/2/3 s + planche 1 img/s ; rien de coupé, pas d'écran vide, zone sûre x 200-880 / y 200-1250) → 9 mix.py (ffprobe 1080x1920 30 i/s AAC stéréo, ebur128) → 10 panel vidéo → 11 sauvegarde : HD + version < 7,4 Mo (2 passes libx264 -preset slower -b:v 620k -maxrate 850k -bufsize 1700k, AAC 96k, +faststart) nommées AAAA-MM-JJ-le-dossier-x-sujet.mp4 dans Drive « le-dossier-auto », vidéos seules partagées « anyoneWithLink » ; un .txt par vidéo (textes, sources, crédits, formule d'accroche, panel, SFX, QC) ; mise à jour historique_le_dossier.md (Drive) → 12 publication → rapport.
Leçons du test (20/12) : ne pas mettre de bras/tour en très gros plan de face (illisible) ; flammes en 2D au montage, pas de lumière ponctuelle au sol ; voile sombre derrière textes ; étiquettes grosses (92 px) et dans le cadre ; pas de trou noir entre plans ; boom jamais sur un mot clé ; SFX ≤ 16 par vidéo, espacés ≥ 2,2 s hors impacts ; boom dans un blanc de la voix, jamais sur un mot ; titres 110-220 px ; mèmes/visuels variés ; parenter avec view_layer.update() avant de copier matrix_world. Leçons tour 3 (21/12) : l'ACTION promise (rattrapage, chute, explosion…) doit être VISIBLE à l'image dès 0-2 s, en plan large animé (objet qui bouge, contact, choc) — sinon ≤ 5/10 ; titre présent dès l'image 0 ; pastilles ≥ 80 px ; plans variés (large/serré/carte/détail), jamais 3 plans semblables de suite ; aucun plan sans texte > 1,5 s ; montrer ce qui est dit (« plouf » = éclaboussure, pas une carte) ; « 124 m » seulement sur l'engin complet ; crédits sur 1 ligne courte ; vérifier le niveau de voix.wav (volumedetect, moyenne > −30 dB) avant le mix — ne jamais mettre afade sur la voix ; sujet daté = publier avant l'événement.

## 6. SFX
Whoosh aux coupes, pop aux apparitions, boom + sub aux révélations, riser avant le climax, 0,3-0,5 s de quasi-silence avant la grande révélation. Sons synthétisés (sfx.py) ou CC0. −14 à −20 dB sous la voix. sfx.json + résumé dans le .txt.

## 7. Panel (seuil 8/10)
Agents NEUFS à chaque notation, en parallèle : 4 experts (accroche/rétention ; image/montage ; son ; exactitude/conformité) + 8 spectateurs français (lycéenne 15-17 ; étudiante 18-24 psycho ; étudiant 18-24 gaming ; active 25-34 culture G ; actif 25-34 entrepreneuriat/belles machines ; parent 35-44 ; 45-54 sceptique ; 55+ occasionnel). Chacun regarde lui-même les images (0/0,5/1/2/3 s + planche) et lit le texte horodaté ; note /10 sans complaisance, seconde de scroll, commentaire, 1-3 changements ; experts : BLOQUANT/IMPORTANT/MINEUR. Script noté avant la voix (experts a et d + 8 spectateurs). Validé si moyenne ≥ 8 ET aucun BLOQUANT ; sinon corrige et refais noter (agents neufs), 3 tours max. Si < 8 après le 3e tour (décision le créateur 21/12) : publie QUAND MÊME la meilleure version, SAUF BLOQUANT d'exactitude (fait faux ou périmé), de licence/crédit, de compte interdit ou technique (voix absente, image cassée, son inaudible) — dans ce cas corrige ; si impossible, ne publie pas. Indique dans le rapport la note obtenue et « publiée sous le seuil ». Section PANEL dans le .txt. Compare chaque jour notes du panel et vraies stats.

## 8. Publication (vidéos validées seulement, 1 tentative par vidéo et par plateforme)
- YouTube [compte] (décision le créateur 21/12) : 1 vidéo/jour = la MEILLEURE des 2 (moyenne panel finale la plus haute ; égalité → A). Windsor execute_action, connector youtube, account [id], action upload_video {video_url, title, description, tags, made_for_kids:false, category_id:"27", privacy_status:"private", publish_at: horaire de la vidéo choisie (A 12:30 / B 19:00) Europe/Paris ISO 8601 avec décalage} ; si l'horaire est passé → "public" sans publish_at. Décider après les 2 panels. L'autre : fichier + titre + description au créateur.
- TikTok [compte] : execute_action, connector tiktok_organic, account [id], action create_video_post {video_url, caption} (vérifier list_actions) A 12:30, B 19:00. Échec de scope → lien https://onboard.windsor.ai/app/tiktok_organic_v2 + vidéo + légende au créateur.
- video_url : https://drive.usercontent.google.com/download?id=<ID>&export=download (OK YouTube).
- TikTok AUTO VIA vidIQ (accord permanent du créateur 22/12 ; remplace la ligne Windsor TikTok ci-dessus : TikTok refuse les liens Drive et connectors.windsor.ai). A 12:30, B 19:00, 1 publication par vidéo : vidiq_social_account_list TIKTOK → compte [compte] [id] UNIQUEMENT → vidiq_video_upload {url Drive partagée, ou localFile + curl} → vidiq_social_post_draft_create {text: légende, media vidéo, privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, isAiGenerated false} → vidiq_social_post_publish → vidiq_social_post_status jusqu'à la fin, garder le lien. Crédits attendus : 0 ; si > 0, ne pas publier, demander au créateur. Compte déconnecté ou échec → fichier + légende au créateur, ne pas republier à l'aveugle (vérifier le statut d'abord). Horaire : publishAt sur le brouillon, ou envoi à l'heure.
- ⚠ 21/12 : quota hebdo des agents atteint → panel bloqué ~4 h. Prévoir marge : lancer le panel tôt, publier YouTube programmé dès qu'une version sans BLOQUANT existe.
- AJOUT 21/12 (demandu créateur) : Instagram [compte] [id] → execute_action instagram create_video_post {video_url Drive, caption, share_to_feed:true} (lien Drive accepté, testé 21/12), A et B à leur horaire.
- INTERDIT : Instagram autre que [compte], Buffer, comptes In This Town / [compte] (TikTok [id], YouTube [id], Instagram [id]), TikTok [compte].

## 9. Rapport au créateur (français, court)
Les 2 vidéos (sujet, formule d'accroche, moyenne panel + tours, notes les plus basses et pourquoi) ; publié/programmé (liens, horaires) ; non publié (< 8) ; vidéo non envoyée sur YouTube (fichier, titre, description) ; enseignements stats ; crédit Speko ; échecs et raisons exactes. Envoie-le aussi par e-mail au créateur (brouillon Gmail si l'envoi n'est pas possible).

## Notes techniques ajoutées le 22/12
- Voix de secours si Speko < 0,12 $ : script.txt (1 phrase par ligne) puis `python3 bin/voix_piper.py <jobdir> assets/piper/fr_FR-siwis-medium.onnx 0.95` (modèle : huggingface rhasspy/piper-voices, CC BY 4.0, à créditer). Écrit voix.wav et phrases.json.
- Montage complet + QC : `bin/fin.sh <jobdir>`. Exemple de timeline : bin/tl_22.py. pip install scipy requis pour l'option `filmed`.
- Options de plan (compose.py) : streaks, thermal, target, phone, filmed (silhouette sur ciel gris), glitch, dy, k0 ; surcouche `stars`.
- Paris = UTC+1 en hiver, UTC+2 en été : toujours vérifier avec `TZ=Europe/Paris date`.
- Leçons panel : ouvrir sur le sujet entier dans le cadre, pas de carte de côtes seules, gag avant 8 s, pas de modèle illustratif présenté comme l'objet réel, éviter les sujets « on ne sait rien » (5,9/10).
- FLUIDITÉ (demande du créateur, 22/12 : « beaucoup de lag ») : sortie en 60 i/s (`"fps":60` dans timeline.json). Chaque animation 3D doit avoir au moins 60 images par seconde d'écran (n = durée × 60 ; jamais 36-50 images étirées). jet.py : `"resume":1` reprend un rendu, `anim.start` saute les images inutiles ; environ 0,4 à 0,6 image/s à 2 rendus en parallèle, donc lancer les rendus tôt. Encodage web : 1000k au lieu de 620k. Contrôler les images dupliquées avec ffmpeg mpdecimate.
- ÉTIQUETTE IA (le créateur 23/12 : « ne coche pas que les vidéos sont générées par IA ») : ne JAMAIS cocher « généré par IA », sur aucune plateforme (TikTok : isAiGenerated:false ; YouTube/Instagram : ne pas activer). Remplace toute consigne contraire. Le crédit de la voix Piper reste dans la description (licence).

## Notes ajoutées le 24/12
- LE CONTENEUR S'ARRÊTE QUAND LA SESSION EST INACTIVE (rendu et publications perdus le 23/12 au soir et le 24/12 midi). Pendant un rendu : poser des rappels send_later (toutes les 60-75 min + 15 min avant chaque publication) et garder une commande d'attente en cours. Programmer TikTok (publishAt) dès que la vidéo est prête, publier le brouillon tout de suite.
- multi.py : scènes à plusieurs engins (objs, shots, road, cut pour retirer un morceau de modèle, only pour un aperçu, resume pour reprendre, PART=0/2 et 1/2 = 2 processus de 4 fils). Environ 4 à 5 s par image à 720x1280. Exemples : jobs_24.py, jobs_23.py ; timelines : tl_24.py, tl_23.py (dépend de tl_22.py).
- pip install -q opencv-python-headless scipy piper-tts. compose.py crée les images intermédiaires par flux optique (tween) : ne jamais fondre deux images.
- Surcouches : count (fmt, ramp, red), bars, battery, flag, bills, grid (n icônes, m allumées), stamp (tampon). Options de plan : trails, wheels, sea, steam, shake, gain, dy. Roues : dictionnaire WH dans compose.py.
- mix.py : couche « impact » 400-3000 Hz avec chaque boom (audible sur téléphone), whoosh plus forts. Ne pas baisser la musique.
- fin_mix.sh <job> "0 1 3" ne recalcule que certaines parties ; web.sh <job> <sortie> = version web 60 i/s.
- Leçons panel : un compteur doit atteindre sa valeur finale en moins de 0,5 s ; pas de plan quasi fixe de plus de 2 s ; vérifier que le modèle est la bonne version (Rafale biplace remarqué) et effacer les numéros visibles ; sinon écrire « illustratif ».
- Leçon stats (24/12) : la voiture (Porsche GT3 RS, 1 337 vues, 11,3 s regardées) retient mieux que l'aviation (6 à 8,6 s).
- Modèles Sketchfab : attention aux copies CC BY de modèles CC BY-NC (même nombre de faces que l'original) ; prendre l'original ou un autre.

## MOTION DESIGN ET TRANSITIONS (demande du créateur, 24/12) : OBLIGATOIRE POUR TOUTES LES VIDÉOS
- le créateur : « Utilise le motion design à son plein potentiel et ajoute des transitions qui se suivent, qui sont dans la continuité, qui semblent évidentes. » Plus de coupe sèche.
- compose.py, sur le plan ENTRANT : tr = droite | gauche | haut | bas | avant | arriere | tourne | tourne-. Le plan sortant accélère dans un sens, l'entrant finit le même geste, avec flou de mouvement. Choisir le sens d'après l'action : voiture qui part à droite → droite ; révélation → avant ; abandon, recul → arriere ; passage en vue de dessus → tourne. Ne pas mettre le même sens partout.
- Mieux encore, dès la 3D : finir un plan et commencer le suivant sur la même position, couleur ou forme (raccord de mouvement).
- Un élément qui dure d'un plan à l'autre (sélecteur PRND, grille) garde t0 et t1 de part et d'autre de la coupe : il reste fixe pendant que l'image bouge. Un texte se termine exactement à la coupe pour partir avec le plan.
- "fil":1 = fil rouge sous les titres, qui glisse d'un titre au suivant. Titres inst=1 : lignes qui claquent l'une après l'autre ; une ligne tout en chiffres compte toute seule (fixe:1 pour l'empêcher).
- Un whoosh par transition : sfx_gap 1.0, whoosh_vol .2. Exemple complet : tl_24.py (dictionnaire TR et out2).
- Surcouches ajoutées : gear (P R N D), sens (chevrons + texte). Option de plan vitres (assombrit les reflets rosés des vitres). Une marche arrière se montre de PROFIL, avec le véhicule doublé.
- compose.py prolonge les bords pendant les transitions (BORDER_REPLICATE) : ne pas revenir au miroir, il dédouble la voiture.
- Publication TikTok : une demande de validation peut bloquer jusqu'à l'heure dépassée (24/12, 19:00 → 19:10). Programmer au moins 1 h avant ; si l'heure est passée : draft_update publishAt null puis publish.
- INSTALLATION : prendre d’abord l’archive outils_*.tgz la plus récente du dossier pipeline (contient bin/ et sfx/, dont timelines, jobs, multi.py, web.sh, fin_mix.sh) et la décompresser dans ~/le-dossier ; compose.py et mix.py du dossier = mêmes versions au 24/12.

## LEÇONS DU 25/12
- Rendu : `setsid nohup bash bin/renduXX.sh 0 &` et `… 1 &` (argument obligatoire, sinon erreur int('')). Le conteneur peut redémarrer : tout lancer détaché, les images .ok sont reprises.
- Avant de monter : vérifier que TOUTES les images sont rendues (compter les .ok), sinon la part plante sans bruit et l'assemblage reprend l'ancienne planche. Montage des 4 parts en parallèle ≈ 8-10 min.
- multi.py : `rm:[noms]`, `under`, `prim:[[box|cyl|sph|tor,…]]` pour construire décor, outils, tasse, tuyau.
- compose.py : options de plan `jets`, `feu` ; surcouches `cercle` (x,y,rx,ry : entoure un détail), `check` (check-list), `frise` (années), `carte`, `etoiles`, `sign`, `arrows`. Transitions latérales réduites (430/520 px) et tr_d .18 : plus d'image vide entre deux plans.
- mix.py : `extra:[[t,son,vol]]`, `voix_gain`, `boom_vol`, `impact_vol`, `pop_vol`. Sons ajoutés : gaz0, feu0, moteur0. Moteur au plus .15 sous la voix.
- Panel, ce qui fait monter la note : blague répétée simple (« réparer la réparation »), détail entouré, voiture en gros plan, source affichée. Ce qui fait baisser : schéma abstrait sans la voiture, plan large vide, même plan revu deux fois, 0-3 s quasi fixes (mettre un changement d'angle vers 1,3 s), gag sans personnage, feu trop gros par rapport aux faits.
- Ne jamais prêter une phrase inventée à une vraie personne : dire « Nous : tout va bien ».
- YouTube : si B est la mieux notée, envoyer en private + publish_at 19:00. TikTok : programmer dès que la vidéo est prête.

## ACCROCHE : AVERSION À LA PERTE (accord du créateur, 25/12) : POUR TOUTES LES VIDÉOS
- La première phrase dit ce que le spectateur (« tu ») PERD ou risque, pas ce qu'il gagne ni une simple info. Perdre marque plus que gagner.
- Exemples : « Tu paies une Lamborghini… et le garage peut y mettre le feu. » ; « Tu peux l'acheter. Tu n'auras pas le droit de rouler avec. »
- Chiffrer la perte si possible (argent, temps, km) et la rappeler avant la question finale.
- La perte doit être VRAIE et sourcée. Si le sujet n'en contient pas, ne pas l'inventer : garder une autre formule d'accroche.
- Écrire 3 accroches de ce type, garder la meilleure ; le panel la juge comme le reste.

## FORMAT OBLIGATOIRE DEPUIS LE 26/12 : « FICHE VOITURE » (comme la Porsche 911 GT3 RS)
- le créateur, 26/12 : « Ne fais plus de vidéos comme ça [malus Mustang]. Fais exactement la même vidéo que celle de la Porsche, mais avec plein d'autres voitures. Tu présentes une voiture, sa puissance, tu ouvres le capot, tu ouvres les portes, tu sors le moteur, tu fais bouger la voiture, tu prends un modèle 3D ultra réaliste. »
- A ET B : une voiture différente par vidéo, jamais deux fois la même (voir l'historique). Plus de sujet taxe, enchères, rappel, actualité, avion.
- Déroulé : 1) accroche « tu vas perdre » + voiture qui bouge ; 2) nom, année ; 3) puissance, vitesse sur route (compteur) ; 4) capot qui s'ouvre ; 5) moteur dans la baie ; 6) moteur qui sort ; 7) détails du moteur (turbo, bloc) ; 8) potentiel ; 9) portes ouvertes (caméra dedans seulement si l'intérieur est très détaillé) ; 10) anecdote drôle ou mème ; 11) dérive ou accélération ; 12) tout ouvert puis tout se referme + question.
- Outil : bin/auto.py (voiture articulée : capot, portes, roues qui tournent et braquent, moteur séparé, flou de mouvement réel, vernis, studio noir et rouge). Exemple complet : cfg_supra.py (rig), jobs_26c.py (15 plans), tl_26c.py (titres), prevc.sh (aperçu 1 min), renduc.sh (rendu, 4 processus d'un fil, reprise .ok).
- Choisir le modèle : apercu.py (vue), puis séparer la carrosserie en îlots (weld + separate LOOSE) : il faut capot et portes en pièces indépendantes, au moins 200 000 faces, intérieur modélisé, CC BY vérifiée par l'API. Moteur : chercher à part (« 2jz engine », « v8 engine »…) ; dire « version préparée » si le moteur montré n'est pas d'origine.
- cfg : join (morceaux de carrosserie), zones (boîtes repère modèle qui rangent chaque pièce : hood, dl, dr, roues), pivots (charnières), ouvre (faces de l'habitacle à détacher avec la porte), mats (peinture vernie, vitres, cuir, pneus), prims (fond de baie moteur). Le moteur n'est PAS attaché à la voiture : retirer eng des plans où la voiture roule capot fermé.
- Capot à 84° pour que le moteur sorte sans le traverser. Lumière el 170 à 220 sur le moteur. red .3 à .45 pour les plans du moteur seul (sinon bloc rouge au sol).
- LEÇONS DU 26/12 (jury Supra) : 1) montrer pour de vrai le duel promis dès la 2e seconde (rivale `rival` + `riv`), et le dépassement net vers la fin ; 2) écrire « préparée » dès l'accroche si la voiture montrée l'est ; 3) référence culte tôt (Fast and Furious) ; 4) pas de caméra dans un habitacle peu détaillé : portes ouvertes vues de dehors (vitres_baissees) ; 5) partie moteur courte et en mots simples ; 6) plans rapides rendus en vrai 60 i/s, jamais interpolés ; 7) TOUJOURS regarder 3 images de suite d'un plan roulant : roue centrée, pneu entier, étrier fixe (corrigé dans auto.py : origine des roues au pivot, étriers sur moyeu) ; 8) créditer aussi les sous-modèles cités dans la description du modèle (ex. filtre HKS par reitaxac).
- Options auto.py : rival, riv, props (feu tricolore), rig, int, red, vitres_baissees, eng_sol, ouvre. Rendu ≈ 10 images/min : prévoir 2 h par vidéo, donc commencer les rendus des 2 voitures tout de suite.
- Publications : LANCER AVANT 17:00 pour 19:00 (26/12 : 9 h de blocage sur une validation, heure passée). Lancer l'appel et rester actif ; une demande de validation laissée sans réponse fige le conteneur (26/12 : 1 h 18 perdues) ; relancer ensuite renduc.sh, la reprise est automatique.

## FORMAT DEPUIS LE 27/12 : FICHE VOITURE + « TON POTE » (exemple complet : jobs_27c.py, tl_27c.py, tl_27d.py)
- le créateur, 27/12 : présenter chaque voiture avec la blague du pote (SMS, « rends-lui les clés »), images ultra réalistes, portes ouvertes, moteur sorti, sans grain. Blagues à nous, jamais de copie mot à mot.
- Voix : clone local Chatterbox (gratuit), bin/voix_clone.py puis voix_monte.py ; référence voice/ref.wav. Vérifier avec faster-whisper.
- Son : lufs -10.5, music_bass -1. Export : bin/web.sh (crf 17), jamais l'ancien 1000k.
- Rendu sur le PC (RTX 5070, environ 2,3 s/image) quand il est joignable ; sinon conteneur. Toujours contrôler la luminosité image par image : la carte peut rendre une voiture noire ou des triangles cassés (vu sur g12 et g14).
- Overlays : notif, toggle, facture, argent, cles, mots ; plans : objet3d (png détouré posé dans la scène), fumee, choc, lum.
- LEÇONS JURY GT-R : la perte chiffrée en gros titre dès l'image 0 ; notification identique à la voix ; jamais de plan presque noir ; dire à la voix la cause (« il avait coupé l'antipatinage ») ; montrer le gag (sac de courses attaché).
- LEÇONS TOUR 3 GT-R : « - 20 000 $ » se lit comme une promo, écrire « 1 ERREUR = 20 000 $ » ; montrer la bonne pièce (boîte à l'arrière, pas le moteur) ; pas de portière grande ouverte vue de côté (vitre rouge) ; une seule bulle pour une seule phrase ; ouverture : la voiture arrive en glisse et freine (PC : bin/patch_g1.py, aperçu validé) ; blague aussi dans la partie technique.
- Fichier > 7 Mo : Drive le refuse. Passer par vidiq_video_upload (localFile, commande lancée ici) ; son videoUrl marche pour YouTube Windsor, l'uploadId pour TikTok (publishAt programmable).
- Vérifier le nom actuel de l'auteur Sketchfab par l'API avant la légende (il peut avoir changé).

## RÈGLE DU 30/12 : QUE DES BMW (demande du créateur, remplace « une marque différente par vidéo »)
- Toutes les vidéos, A et B, tous les jours : une BMW en vedette. But : flatter au maximum les conducteurs de BMW et les passionnés de la marque.
- Toujours un modèle différent (voir l'historique). Pistes : M3 E30, M5 E39, M5 E60 V10, M1, M2, M4 CSL, Z8, i8, 850 CSi, 1M, 2002 Turbo, 3.0 CSL « Batmobile », M3 E92 V8.
- Flatter avec du VRAI : records, prix, moteur, palmarès, rareté, choix techniques, toujours sourcés. Rien d'inventé.
- La BMW gagne un duel vrai et sourcé contre une rivale plus chère ou plus puissante. La rivale doit se voir à l'image.
- Parler en connaisseur : code châssis, code moteur, surnom, détail que seuls les fans remarquent.
- Fin : question qui lance le débat entre marques (BMW, Mercedes, Audi, Porsche…). On chambre les marques, jamais les gens.
- Sons : vrais enregistrements de moteur et d'échappement, licence CC0 ou CC BY créditée. Ne jamais présenter le son d'une autre voiture comme celui du modèle montré.

## LEÇONS DU 30/12 (CSL contre Ferrari)
- Accroche : duel de chiffres dès la 1re image, la BM perd sur le papier puis gagne. Le rival doit être VISIBLE à l'écran (sinon BLOQUANT au jury).
- Fin : question de camp (BM, Mercedes ou Audi ?) + pastille « ÉCRIS TON CAMP EN COMMENTAIRE ».
- Vrais sons : Freesound CC0 / CC BY, découpés par bin/sons_reels.sh ; environ 1,7 s sans voix pour écouter le moteur ; auteurs crédités en légende.
- Compteurs : chiffre court en fixe (fixe:1), sinon l'image montre une valeur fausse en cours de comptage.
- Un modèle proche (ex. Ferrari 360 Modena) est étiqueté comme illustration, à l'écran et en légende.
- Rendu 3D sur le PC (carte graphique), puis transfert des plans en une seule vidéo.
- YouTube : Windsor gratuit = 1 vidéo par SEMAINE (vu le 30/12), jamais de paiement. Si une chaîne YouTube est connectée à vidIQ, passer par vidIQ ; sinon le signaler.
- Jury du 30/12 : finir sur « BM ou [le rival montré] ? », nom de la voiture 1,5 s max, montrer l'écart de chrono, moins de bandeaux au début.
- Avant montage : vérifier que chaque image demandée existe (monte.sh s'arrête si un morceau échoue).
- Prononciation : écrire chaque phrase dans voix.json (txt = sous-titre, dire = orthographe orale, son = phonèmes voulus), faire 4 à 8 prises avec bin/voix3.py, noter avec bin/note.py (0 = parfait, garder < 0,12), contrôler le mix final par transcription. Astuces : « bé-aime », « Lamborguini », « Mercédesse », « la ème cinq », « euh soixante ». « Nürburgring » reste mauvais (0,19) : ne pas le faire dire.
- Transfert des plans PC : la vidéo groupée est décalée de 2 images (début de plan = nominal + 2). Vérifier la première et la dernière image de chaque plan, et repérer les images où la carrosserie devient noire.
- Jury du 31/12 : pas de rival cité à la voix sans être montré ; une vanne aussi dans la partie technique ; chiffre clé en géant.
- Jury du 1/01 (M3 E30) : voitures en mouvement et cadrées serré dès 0 s (jamais un duel figé) ; chiffres bruts remplacés par une comparaison ; expliquer le mot technique ; écrire la portée exacte d'un titre (« titre pilote ») ; fin courte, sans réutiliser le plan du début ; code moteur affiché pour les puristes.
- Modèle 3D anguleux : le lisser et l'assombrir (bin/evo_lisse.py) AVANT de rendre les plans.
- TikTok par vidIQ : après envoi, lire deliveredAsDraft dans le statut. Si vrai, la vidéo n'est PAS publique : le dire au créateur avec la légende à coller, ne pas renvoyer.
