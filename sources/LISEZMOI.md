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
