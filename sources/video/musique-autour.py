# Musique originale de la vidéo kali « Une heure devant vous, tout autour » (semaine du 4 janvier 2027, 23,5 s).
# Sol majeur, 120 à la noire, progression sol, mi mineur, do, ré ; une allure de marche : piano doux (synthèse additive,
# accords en contretemps), basse pincée sur les temps, charleston fermé en croches, petite caisse au balai sur 2 et 4.
# Deux notes d'alerte pour le rendez-vous annulé (la musique attend jusqu'au bouton), un déclic sur « Tout autour », un
# balayage quand l'anneau s'ouvre, une note par entreprise de la cible, trois notes qui montent avec les « + », un trait
# de flûte douce pour le trajet à pied, la chute de l'épingle, accord de sol majeur 7 sur le logo. Aucun échantillon.
import numpy as np
from musique_commun import *
DUR = 23.5; N = int(SR * DUR); BPM = 120; B = 60 / BPM; BAR = 4 * B
CH = [(43, [59, 62, 67, 71]), (40, [59, 64, 67, 71]), (36, [60, 64, 67, 72]), (38, [57, 62, 66, 69])]
pia = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N)
def piano(f, d=1.2, v=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * (2.5 + k * 1.3)) for k, a in [(1, 1), (2, .5), (3, .25), (4, .12)])
    return x * adsr(n, .004, .15) * v
def pince(f, d=.5):
    n = int(d * SR); tt = np.arange(n) / SR
    return lp(np.sign(np.sin(2 * np.pi * f * tt)) * .3 + np.sin(2 * np.pi * f * tt), 900) * np.exp(-tt * 7) * adsr(n, .003, .05)
def flute(f, d):
    n = int(d * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * tt + .004 * np.sin(2 * np.pi * 5 * tt) * f / 5) + .08 * lp(bruit(n), 3000)
    return x * adsr(n, .08, .25)
DEB, FIN = 4.85, 20.9   # la marche démarre quand on touche « Tout autour »
for b in range(int(np.ceil((FIN - DEB) / BAR))):
    st = DEB + b * BAR; root, nt = CH[b % 4]
    for q in range(8):
        s = st + q * B / 2
        if s >= FIN: break
        if q % 2 == 1:  # accords en contretemps
            for m in nt: add(pia, piano(note(m), .6, .18), s)
        k = int(.05 * SR); add(dr, hp(bruit(k), 7000) * decay(k, 80) * (.25 if q % 2 else .15), s)
        if q % 2 == 0:
            add(bas, pince(note(root - 12 + (7 if q == 4 else 0))), s)
        if q in (2, 6):
            k = int(.18 * SR); add(dr, lp(hp(bruit(k), 900), 5000) * decay(k, 22) * .3, s)
# avant la marche : une nappe de piano tenu, en suspens
for m in [55, 59, 62, 66]: add(pia, piano(note(m), 3.6, .22), .3)
for m in [52, 55, 59, 62]: add(pia, piano(note(m), 2.8, .2), 2.4)
# les événements de l'image
add(fx, piano(note(83), .5, .8), .9); add(fx, piano(note(79), .9, .8), 1.08)   # le rendez-vous annulé
k = int(.04 * SR); add(fx, hp(bruit(k), 3000) * decay(k, 120) * .6, 4.85)         # le déclic
n = int(1.2 * SR); tt = np.arange(n) / SR                                          # l'anneau qui s'ouvre
add(fx, np.sin(2 * np.pi * np.cumsum(400 + 900 * tt / 1.2) / SR) * np.sin(np.pi * tt / 1.2) * .18, 6.0)
for i, m in enumerate([79, 83, 86, 88, 91, 95]): add(fx, piano(note(m), .7, .55), 8.9 + i * .18)  # la cible
for i, m in enumerate([74, 79, 83]): add(fx, piano(note(m), .8, .7), 14.6 + i * .9)               # les « + »
for i, m in enumerate([79, 81, 83, 86]): add(fx, flute(note(m), .4) * .35, 18.1 + i * .35)        # le trajet
n = int(.5 * SR); tt = np.arange(n) / SR                                                         # l'épingle tombe
add(fx, np.sin(2 * np.pi * np.cumsum(900 - 700 * tt / .5) / SR) * np.exp(-tt * 4) * .25, 21.0)
add(fx, kick(45, 80, 9) * .6, 21.35)
for m in [43, 55, 59, 62, 66, 71]: add(fx, piano(note(m), 2.0, .5), 22.0)                         # sol majeur 7
mix = pia * .7 + bas * .6 + dr * .55 + reverb(fx, .35) * .8
finir(reverb(mix, .18), N, 'musique-autour.wav')
