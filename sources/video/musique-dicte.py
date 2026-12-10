# Musique originale de la vidéo kali « Deux phrases sur le parking » (compte rendu dicté, 23 s).
# Fa majeur, 84 à la noire, progression sol mineur 7, do 7, fa majeur 7, ré mineur 7 ; piano électrique en synthèse
# (sinus et harmoniques, trémolo), basse ronde, baguette sur le cercle et shaker. Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 23.0; N = int(SR * DUR); BPM = 84; B = 60 / BPM; BAR = 4 * B
CH = [(43, [58, 62, 65, 67]), (48, [58, 60, 64, 67]), (41, [57, 60, 64, 65]), (50, [57, 60, 62, 65])]
ep = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N); cl = np.zeros(N)
def epiano(f, d):
    n = int(d * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * tt) + .35 * np.sin(4 * np.pi * f * tt) * decay(n, 6) + .12 * np.sin(6 * np.pi * f * tt) * decay(n, 12)
    trem = 1 + .18 * np.sin(2 * np.pi * 4.5 * tt)
    return x * trem * decay(n, 1.6) * adsr(n, .006, .25)
FIN = 19.8
for b in range(int(np.ceil(FIN / BAR))):
    st = b * BAR; root, nt = CH[b % 4]
    for q, pos in enumerate((0, 1.5, 2.5)):
        if st + pos * B >= FIN: break
        for m in nt: add(ep, epiano(note(m), 1.6) * (.7 if q else 1) / 4, st + pos * B)
    for pos, m in ((0, root), (2, root + 7), (3.5, root + 12)):
        if st + pos * B >= FIN: break
        n = int(B * 1.2 * SR); tt = np.arange(n) / SR
        add(bas, (np.sin(2 * np.pi * note(m - 12) * tt) + .2 * np.sin(4 * np.pi * note(m - 12) * tt)) * decay(n, 3) * adsr(n, .01, .08) * (0 if st < 3.2 else 1), st + pos * B)
# mélodie du clavier à la dictée (6,4 à 10,4 s) : quelques notes, comme une voix
mel = [(6.6, 69), (7.0, 72), (7.4, 74), (8.1, 72), (8.6, 77), (9.3, 76), (9.8, 72)]
for s, m in mel: add(cl, epiano(note(m), 1.2) * .5, s)
def rim():
    n = int(.08 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * tt) * .5 + hp(bruit(n), 2500)) * decay(n, 70)
s = 3.2
while s < FIN:
    add(dr, kick(44, 90, 7) * .8, s)
    add(dr, rim() * .4, s + B)
    add(dr, kick(44, 90, 7) * .5, s + 2.5 * B)
    add(dr, rim() * .4, s + 3 * B)
    if s >= 6.3:
        for q in range(8):
            n = int(.06 * SR); add(dr, hp(bruit(n), 6000) * decay(n, 55) * (.16 if q % 2 else .1), s + q * B / 2)
    s += BAR
# la validation (15,25 s) : deux notes claires
add(fx, epiano(note(84), 1.5) * .5, 15.25); add(fx, epiano(note(89), 1.8) * .45, 15.42)
# le panneau de fin (19,8 s) : accord fa majeur 7 plein et grave
n = int(3.2 * SR); tt = np.arange(n) / SR
add(fx, np.sin(2 * np.pi * (40 + 35 * np.exp(-tt * 12)) * tt) * np.exp(-tt * 2.4) * .8, FIN)
for m in (53, 57, 60, 64, 69): add(fx, epiano(note(m), 3.2) * .35, FIN)
add(fx, epiano(note(81), 2.6) * .35, 20.3)
mix = reverb(ep, .5) * .45 + reverb(cl, .6) * .4 + bas * .35 + reverb(dr, .1) * .55 + reverb(fx, .45) * .6
finir(mix, N, "musique-dicte.wav")
