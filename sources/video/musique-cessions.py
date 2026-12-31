# Musique originale du Short kali « 679 fonds ont changé de mains » (semaine du 4 janvier 2027, 20,5 s).
# Mi bémol majeur, 108 à la noire, progression mi bémol, do mineur, la bémol, si bémol ; vibraphone en synthèse FM
# (trémolo lent), nappe de cordes douces, basse ronde, claquement de doigts feutré sur les temps 2 et 4.
# Un tintement quand la pancarte se retourne, un arpège qui monte avec le compteur, une note par clé, une montée quand la
# note de la fiche grimpe, une cloche pour la question ; un souffle grave quand la serrure se ferme, accord de mi bémol 9
# quand elle s'ouvre sur le logo. Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 20.5; N = int(SR * DUR); BPM = 108; B = 60 / BPM; BAR = 4 * B
CH = [(39, [55, 58, 63, 67]), (36, [55, 60, 63, 67]), (44, [56, 60, 63, 68]), (46, [53, 58, 62, 65])]
vib = np.zeros(N); nap = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N)
def vibra(f, d=1.6, v=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    mod = 1.2 * np.exp(-tt * 6) * np.sin(2 * np.pi * f * 4 * tt)
    x = np.sin(2 * np.pi * f * tt + mod) * np.exp(-tt * 2.2) * (1 + .25 * np.sin(2 * np.pi * 5.5 * tt))
    return x * adsr(n, .003, .2) * v
def corde(f, n):
    tt = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * (1 + d) * tt + p) for d, p in [(0, 0), (.003, 1.1), (-.004, 2.3)])
    return lp(x, 2400) * adsr(n, .5, .6)
FIN = 17.3
for b in range(int(np.ceil(FIN / BAR))):
    st = b * BAR; root, nt = CH[b % 4]; n = int(BAR * SR) + int(.3 * SR)
    for m in nt: add(nap, corde(note(m), n) / 14, st)
    for q in range(8):  # vibraphone en croches, motif qui monte puis redescend
        s = st + q * B / 2
        if s >= FIN: break
        m = nt[[0, 2, 1, 3, 2, 1, 3, 2][q]] + 12
        add(vib, vibra(note(m), 1.1, .5 if q % 2 else .75), s)
    for q in range(4):
        s = st + q * B
        if s >= FIN: break
        k = int(B * .95 * SR); tt = np.arange(k) / SR
        add(bas, np.sin(2 * np.pi * note(root - 12) * tt) * decay(k, 3.5) * adsr(k, .008, .06) * (1 if q in (0, 2) else .55), s)
        if q in (1, 3):
            k = int(.12 * SR); add(dr, hp(bruit(k), 1800) * decay(k, 45) * .35, s)
# les événements de l'image
for i, m in enumerate([75, 79]): add(fx, vibra(note(m), 1.5, .9), 1.0 + i * .18)              # la pancarte se retourne
for i in range(8): add(fx, vibra(note([63, 67, 70, 75, 79, 82, 87, 91][i]), .9, .55), 3.6 + i * .27)  # le compteur
for i, m in enumerate([82, 79, 77, 75, 74]): add(fx, vibra(note(m), 1.0, .6), 7.9 + i * .22)  # une note par clé
for i in range(6): add(fx, vibra(note(70 + [0, 2, 5, 7, 9, 12][i]), .8, .45), 12.1 + i * .2)  # la note monte
n = int(2.4 * SR); tt = np.arange(n) / SR                                                     # la cloche de la question
add(fx, (np.sin(2 * np.pi * note(87) * tt) + .4 * np.sin(2 * np.pi * note(87) * 2.76 * tt)) * np.exp(-tt * 2.5) * .5, 15.4)
n = int(1.2 * SR); tt = np.arange(n) / SR                                                     # la serrure se ferme (le souffle s'assombrit)
add(fx, (lp(bruit(n), 1200) * (1 - tt / 1.2) + lp(bruit(n), 300) * (tt / 1.2)) * np.sin(np.pi * tt / 1.2) * .8 + np.sin(2 * np.pi * 39 * tt) * np.sin(np.pi * tt / 1.2) * .6, 17.3)
for m in [39, 51, 55, 58, 65, 70, 74]: add(fx, vibra(note(m), 2.2, .6) + corde(note(m), int(2.2 * SR)) / 6, 18.45)  # mi bémol 9
mix = vib * .5 + reverb(nap, .3) * .9 + bas * .55 + dr * .5 + reverb(fx, .35) * .7
finir(mix, N, 'musique-cessions.wav')
