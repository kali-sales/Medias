# Les sources des médias kali

- `video/nuit-anim.html` : la vidéo « Une nuit, un secteur à jour » (page animée, rendue image par image). Modèle de style pour les suivantes : fond blanc, fiches blanches à filet gris, repère orange #FF6B2C, mot clé souligné ambre #FFC24B, Plus Jakarta Sans 700-800 et Geist, fin sur le logo kali sales et « Demander une démo · kali-sales.fr ».
- `video/rendu.py` : rend la page en MP4 30 i/s (paysage 1920×1080, vertical 1080×1920). Servir le dossier en local (python3 -m http.server) avant de lancer.
- `video/musique-nuit.py` : musique originale composée par code, sans aucun son extérieur. Chaque nouvelle vidéo reçoit sa propre musique (autre tonalité, autre tempo, autre progression).
- `visuels/` : les images fixes (1080×1350), en HTML rendu par capture.
- Polices : `npm pack @fontsource/plus-jakarta-sans@5 @fontsource/geist-sans@5`, fichiers latin 400 à 800.
- Logos : dépôt kali-sales/project, dossier marque/logo-kali (svg). Couleurs : noir #0B0B0B, orange #FF6B2C, ambre #FFC24B, blanc.
