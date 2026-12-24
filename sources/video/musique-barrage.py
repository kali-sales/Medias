# Musique originale de la vidéo kali « Le barrage, répété avant le vrai appel » (Training, semaine du 28 décembre 2026, 23 s).
# Do majeur, 86 à la noire, en croches balancées ; progression ré mineur 7, sol 7, do majeur 7, la 7 ; piano en synthèse
# additive (accords plaqués sur les contretemps), contrebasse en marche, balais (bruit filtré) et charleston au pied.
# Une sonnerie douce au début, une note par réplique, un accord par critère (majeur s'il est réussi, sinon une note
# sourde), une montée quand le deuxième essai monte à 75, et l'accord final de do 6/9 sur le logo. Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 23.0; N = int(SR * DUR); BPM = 86; B = 60 / BPM; BAR = 4 * B; SW = .62  # part de la première croche
CH = [(38, [53, 57, 60, 64]), (43, [53, 57, 59, 62]), (36, [52, 55, 59, 62]), (45, [52, 55, 61, 64])]
WALK = [[38, 41, 45, 44], [43, 47, 50, 49], [36, 40, 43, 44], [45, 49, 43, 37]]
piano = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N)
def pno(f, d=1.4, v=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * tt * (1 + .0004 * k * k)) * np.exp(-tt * (2.2 + 1.6 * k)) for k, a in [(1, 1), (2, .5), (3, .28), (4, .14), (5, .07)])
    return x * adsr(n, .003, .12) * v
def cb(f, d):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 5) * adsr(n, .01, .06)
def balai(d=.16):
    n = int(d * SR); return lp(hp(bruit(n), 2500), 9000) * adsr(n, .02, .08)
def pied():
    n = int(.06 * SR); return hp(bruit(n), 6000) * decay(n, 45)
FIN = 19.7
DEB = 3.75  # le groupe entre avec Training ; avant, la sonnerie seule
for b in range(int(np.ceil((FIN - DEB) / BAR))):
    st = DEB + b * BAR; root, nt = CH[b % 4]
    for q in range(4):
        s = st + q * B
        if s >= FIN: break
        add(bas, cb(note(WALK[b % 4][q] - 12 + 12), B * .95) * .9, s)
        add(dr, balai() * .22, s); add(dr, balai(.1) * .14, s + B * SW)
        if q in (1, 3): add(dr, pied() * .2, s)
        if q in (1, 3) or (q == 2 and b % 2):  # accords plaqués sur les contretemps
            for m in nt: add(piano, pno(note(m), .9, .22), s + B * SW)
# la sonnerie (0 à 1,9 s) : deux bips doux à 440 et 480 Hz mêlés, deux fois ; puis le décroché (2,0 s)
for s in (0.25, 1.15):
    n = int(.7 * SR); tt = np.arange(n) / SR
    add(fx, (np.sin(2 * np.pi * 440 * tt) + np.sin(2 * np.pi * 480 * tt)) * adsr(n, .03, .15) * .12, s)
add(fx, pno(note(67), 1.2, .5) + 0, 2.0); add(fx, pno(note(65), 1.2, .45), 2.2)
add(fx, pno(note(72), 1.0, .5), 6.6)  # « Lancer l'appel »
for s, m in [(7.9, 74), (8.6, 69), (10.2, 76), (10.9, 69), (11.5, 71)]: add(fx, pno(note(m + 12), .8, .28), s)
# le score : une note par point, puis les critères (réussi : accord majeur ; manqué : note sourde)
add(fx, pno(note(60), 1.2, .4), 12.5)
for i, ok in enumerate([1, 0, 0, 0]):
    s = 12.9 + i * .28
    if ok:
        for m in (72, 76, 79): add(fx, pno(note(m), 1.0, .3), s)
    else:
        add(fx, lp(pno(note(55), .5, .5), 900), s)
for m in (69, 72, 76): add(fx, pno(note(m), 1.4, .25), 14.3)  # « À retenir »
# le deuxième essai monte à 75 (17,2 à 18,1 s)
for i, m in enumerate([60, 64, 67, 71, 72, 76]): add(fx, pno(note(m + 12), .9, .28), 17.2 + i * .15)
# l'onde de la fin (19,75 s) et l'accord de do 6/9 sur le logo (21,0 s)
n = int(1.1 * SR); add(fx, lp(bruit(n), 3000) * adsr(n, .5, .3) * .22, 19.6)
n = int(2.2 * SR); tt2 = np.arange(n) / SR
add(fx, np.sin(2 * np.pi * (36 + 30 * np.exp(-tt2 * 12)) * tt2) * np.exp(-tt2 * 2.4) * .7, 21.0)
for m in (36, 48, 52, 57, 62, 64, 69): add(fx, pno(note(m + 12), 2.0, .32), 21.0)
mix = reverb(piano, .35) * .6 + bas * .45 + reverb(dr, .1) * .55 + reverb(fx, .4) * .7
finir(mix, N, "musique-barrage.wav")
