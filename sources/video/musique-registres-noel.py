# Musique originale du Short kali « La semaine avant Noël, les registres n'ont pas ralenti » (semaine du 28 décembre 2026,
# 20,5 s). La majeur, 104 à la noire, progression la, do dièse mineur, fa dièse mineur, ré ; boîte à musique (partiels
# inharmoniques à décroissance rapide), orgue doux en synthèse additive, basse ronde, grosse caisse feutrée et shaker.
# Une note par jour qui s'allume (gamme montante), un souffle par rangée du tableau, une glissade quand le repère avance,
# un arpège quand la note se remplit, une pluie de notes descendantes sur le damier, accord de la 9 sur le logo.
# Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 20.5; N = int(SR * DUR); BPM = 104; B = 60 / BPM; BAR = 4 * B
CH = [(45, [57, 61, 64, 69]), (49, [56, 61, 64, 68]), (42, [57, 61, 66, 69]), (38, [57, 62, 66, 69])]
orgue = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N)
def boite(f, d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for k, a, dk in [(1, 1, 3.0), (2.76, .35, 6), (5.4, .18, 9), (8.93, .08, 14)]:
        x += a * np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * dk)
    return x * adsr(n, .002, .15)
def orgue_n(f, n):
    tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * tt) for k, a in [(1, 1), (2, .45), (3, .22), (4, .12), (6, .05)])
    return x * (1 + .04 * np.sin(2 * np.pi * 5.2 * tt))
FIN = 17.3
for b in range(int(np.ceil(FIN / BAR))):
    st = b * BAR; root, nt = CH[b % 4]; n = int(BAR * SR) + int(.25 * SR)
    for m in nt: add(orgue, orgue_n(note(m), n) * adsr(n, .18, .35) / 9, st)
    for q in range(4):
        s = st + q * B
        if s >= FIN: break
        m = int(B * .9 * SR); tt = np.arange(m) / SR
        add(bas, np.sin(2 * np.pi * note(root - 12) * tt) * decay(m, 4.5) * adsr(m, .006, .05) * (.9 if q % 2 == 0 else .6), s)
def shaker():
    n = int(.07 * SR); return hp(bruit(n), 5500) * adsr(n, .02, .04)
s = 0.0
while s < FIN:
    for q in range(4):
        x = s + q * B
        if x >= FIN: break
        if x >= 3.9:  # la batterie entre avec le tableau
            add(dr, kick(50, 70, 9) * (.7 if q in (0, 2) else 0), x)
        for h in range(2): add(dr, shaker() * (.12 if h else .08), x + h * B / 2)
    s += BAR
# les sept jours (gamme de la majeur montante)
for i, m in enumerate([69, 71, 73, 74, 76, 78, 80]):
    add(fx, boite(note(m + 12), 1.0) * .45, 0.5 + (i + .5) / 7 * 3.2)
# les trois rangées du tableau : un souffle court chacune
for i in range(3):
    n = int(.35 * SR); add(fx, lp(hp(bruit(n), 1500), 6000) * adsr(n, .2, .12) * .22, 5.0 + i * .45 - .15)
    add(fx, boite(note([81, 85, 88][i]), 1.2) * .3, 5.0 + i * .45 + .25)
# le repère avance (10,2 à 12,2 s) : glissade douce, puis deux notes à l'arrivée
n = int(2.0 * SR); tt = np.arange(n) / SR; f = np.interp(tt, [0, 2.0], [note(64), note(76)])
add(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * adsr(n, .3, .3) * .12, 10.2)
for s, m in [(12.15, 81), (12.3, 88)]: add(fx, boite(note(m), 1.4) * .4, s)
for i in range(4): add(fx, boite(note([76, 78, 81, 83][i]), .8) * .25, 11.0 + i * .22)
# la note qui se remplit (14,1 s) puis les raisons
for i, m in enumerate([69, 73, 76, 81, 85]): add(fx, boite(note(m), 1.0) * .3, 14.1 + i * .2)
for i in range(3): add(fx, boite(note(88), .7) * .2, 14.6 + i * .35)
# le damier (17,3 à 18,4 s) : pluie descendante, puis l'accord de la 9 sur le logo
for i, m in enumerate([93, 92, 90, 88, 85, 83, 81, 80, 78, 76]): add(fx, boite(note(m), .9) * .22, 17.3 + i * .09)
n = int(2.2 * SR); tt2 = np.arange(n) / SR
add(fx, np.sin(2 * np.pi * (45 + 30 * np.exp(-tt2 * 12)) * tt2) * np.exp(-tt2 * 2.4) * .7, 18.4)
for m in (45, 57, 61, 64, 69, 71): add(fx, boite(note(m + 12), 2.2) * .3, 18.4)
add(orgue, orgue_n(note(57), int(2.1 * SR)) * adsr(int(2.1 * SR), .3, 1.2) / 6, 18.4)
mix = reverb(orgue, .45) * .45 + bas * .4 + reverb(dr, .08) * .5 + reverb(fx, .5) * .7
finir(mix, N, "musique-registres-noel.wav")
