# Les sources des médias kali

- `video/nuit-anim.html` : la vidéo « Une nuit, un secteur à jour » (page animée, rendue image par image). Modèle de style pour les suivantes : fond blanc, fiches blanches à filet gris, repère orange #FF6B2C, mot clé souligné ambre #FFC24B, Plus Jakarta Sans 700-800 et Geist, fin sur le logo kali sales et « Demander une démo · kali-sales.fr ».
- `video/rendu.py` : rend la page en MP4 30 i/s (paysage 1920×1080, vertical 1080×1920). Servir le dossier en local (python3 -m http.server) avant de lancer.
- `video/musique-nuit.py` : musique originale composée par code, sans aucun son extérieur. Chaque nouvelle vidéo reçoit sa propre musique (autre tonalité, autre tempo, autre progression).
- `visuels/` : les images fixes (1080×1350), en HTML rendu par capture.
- Polices : `npm pack @fontsource/plus-jakarta-sans@5 @fontsource/geist-sans@5`, fichiers latin 400 à 800.
- Logos : dépôt kali-sales/project, dossier marque/logo-kali (svg). Couleurs : noir #0B0B0B, orange #FF6B2C, ambre #FFC24B, blanc.

## Semaine du 14 décembre 2026

- `visuels/code-siege-salle-de-sport.html`, `visuels/direction-6354-semaine.html` : `{{LOGO}}` se remplace par le
  contenu de `marque/logo-kali/svg/kali-logo.svg` (dépôt kali-sales/project) avant la capture (1080 × 1350).
- `video/direction-anim.html` (Short « 6 354 sociétés ont changé de direction », 20 s, vertical seul) et
  `video/dicte-anim.html` (« Deux phrases sur le parking », le compte rendu dicté, 23 s, paysage et vertical) :
  rendus par `video/rendu-page.py <page> <h|v> <durée> film <sortie.mp4>` (il sert lui-même le dossier ; les polices
  dans `fonts/` à côté de `video/`, le logo dans `video/logo.svg`).
- Musiques : `video/musique-direction.py` (ré majeur, 112 à la noire, ré, fa dièse mineur, sol, la ; marimba FM) et
  `video/musique-dicte.py` (fa majeur, 84 à la noire, sol m7, do 7, fa maj7, ré m7 ; piano électrique), avec
  `video/musique_commun.py` ; ramenées à -14 LUFS par `loudnorm` de ffmpeg en deux passes.

## Semaine du 21 décembre 2026

- `visuels/capture.py <page.html> <logo.svg> <sortie.png>` : capture une image fixe 1080 × 1350 en remplaçant `{{LOGO}}`
  par le logo du dépôt kali-sales/project (`marque/logo-kali/svg/kali-logo.svg`) ; dit si la page déborde.
- `visuels/fichiers-prospects-versions.html` (humour, Terrain : les sept versions du fichier de prospects, relaie le
  guide du 21 décembre) et `visuels/creations-12001-villes.html` (12 001 créations au BODACC du 7 au 13 décembre,
  cercles à surface proportionnelle par ville ; chiffres du catalogue kali lus le 17 décembre).
- `video/creations-anim.html` (Short « 12 001 créations en sept jours », 20,5 s, vertical seul : compteur et grille de
  points, cercles des villes, liste du matin ; plans qui glissent de côté, fin en volets noirs et logo dévoilé de gauche
  à droite) et `video/hors-reseau-anim.html` (« Sans réseau, la visite continue », 23 s, paysage et vertical : barres de
  réseau qui tombent, fiche hors ligne, note en attente, chiffres du jour, réseau revenu ; plans en fondu flou, fin en
  quatre barres noires qui montent puis se retirent).
- Musiques : `video/musique-creations.py` (si bémol majeur, 100 à la noire, si bémol, sol mineur, mi bémol, fa ; cordes
  pincées Karplus-Strong) et `video/musique-hors-reseau.py` (mi mineur, 92 à la noire, mi mineur, do, sol, ré ; nappe
  filtrée et cloches FM, le filtre se ferme quand le réseau tombe).
- `video/assembler.py <muette.mp4> <musique.wav> <sortie.mp4>` : pose la musique à -14 LUFS (loudnorm en deux passes).

## Semaine du 28 décembre 2026

- `visuels/registres-semaine-noel.html` (Le secteur a bougé : trois relevés empilés, créations, changements de direction,
  ventes et cessions de fonds, du 17 au 23 décembre face à la semaine d'avant ; chiffres du catalogue kali lus le
  24 décembre). Capture : `visuels/capture.py`.
- `video/registres-noel-anim.html` (Short « La semaine avant Noël, les registres n'ont pas ralenti », 20,5 s, vertical seul :
  le semainier qui s'allume, le tableau qui monte par rangées, la frise des premières semaines, une fiche fictive et ses
  raisons ; plans qui montent comme des feuillets, fin en damier de jours qui se retourne en vague diagonale) et
  `video/barrage-anim.html` (« Le barrage, répété avant le vrai appel », Training, 23 s, paysage et vertical : l'accueil qui
  décroche, l'objectif « Passer le barrage », l'appel joué par kali intelligence, le score sur 100 et sa grille, les
  séances ; plans qui arrivent de loin et poussent le précédent vers l'avant, fin en onde de voix qui couvre l'écran).
- `video/ia.svg` : la marque de kali intelligence, copie de `marque/logo-kali/ia/kali-ia.svg` (dépôt kali-sales/project) ;
  `rendu-page.py` attend désormais qu'elle soit posée (`[data-ia]`) avant la première image.
- Musiques : `video/musique-registres-noel.py` (la majeur, 104 à la noire, la, do dièse mineur, fa dièse mineur, ré ; boîte
  à musique et orgue doux) et `video/musique-barrage.py` (do majeur, 86 à la noire en croches balancées, ré mineur 7,
  sol 7, do majeur 7, la 7 ; piano, contrebasse en marche, balais), posées à -14 LUFS par `video/assembler.py`.

## Semaine du 4 janvier 2027

- `visuels/plombiers-code-naf-2025.html` (Les coulisses, humour : le même filtre « Plombiers 43.22A » plein fin décembre,
  vide début janvier, une touffe d'herbe sèche dessinée en code qui traverse l'écran ; la fiche kali aux deux codes ;
  codes de l'Insee, NAF 2025) et `visuels/cessions-679-cles.html` (Le secteur a bougé : 679 ventes et cessions de fonds du
  24 au 30 décembre, un trousseau dont chaque clé est un département ; chiffres du catalogue kali lus le 31 décembre).
  Capture : `visuels/capture.py`.
- `video/cessions-anim.html` (Short « 679 fonds ont changé de mains », 20,5 s, vertical seul : la pancarte qui se retourne,
  le compteur et ses jours de parution, les clés par département, une fiche fictive dont la note monte avec la reprise ;
  plans qui pivotent comme une clé ; fin en trou de serrure qui se ferme sur le noir puis s'ouvre sur le logo) et
  `video/tout-autour-anim.html` (« Une heure devant vous, tout autour », 23,5 s, paysage et vertical : le rendez-vous
  annulé, la Carte et « Tout autour », l'anneau de 500 m, la cible en couleur et le reste en gris, les « + », la tournée à
  pied ; plans qui glissent comme une carte qu'on fait défiler ; fin en épingle de carte qui couvre l'écran et s'ouvre en
  rond sur le logo). Rendu : `video/rendu-page.py`.
- Musiques : `video/musique-cessions.py` (mi bémol majeur, 108 à la noire, mi bémol, do mineur, la bémol, si bémol ;
  vibraphone FM et cordes douces) et `video/musique-autour.py` (sol majeur, 120 à la noire, sol, mi mineur, do, ré ; piano
  en contretemps, basse pincée, balais ; la marche démarre au bouton « Tout autour »), posées à -14 LUFS par
  `video/assembler.py`.
