# Musique originale de la vidéo kali « Sans réseau, la visite continue » (semaine du 21 décembre 2026, 23 s).
# Mi mineur, 92 à la noire, progression mi mineur, do, sol, ré ; nappe douce en dents de scie filtrée, cloches en synthèse
# FM, basse pulsée. Le réseau qui tombe ferme le filtre et retire la batterie ; son retour (16,7 s) rouvre tout.
# Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 23.0; N = int(SR * DUR); BPM = 92; B = 60 / BPM; BAR = 4 * B
CH = [(40, [52, 55, 59, 64]), (36, [52, 55, 60, 64]), (43, [50, 55, 59, 62]), (38, [50, 54, 57, 62])]
nappe = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N)
def scie(f, n):
    tt = np.arange(n) / SR; x = np.zeros(n)
    for k in range(1, 12): x += np.sin(2 * np.pi * f * k * tt * (1 + .0015 * (k % 3 - 1))) / k
    return x
def cloche(f, d, i=2.2):
    n = int(d * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * f * tt + i * np.exp(-tt * 3) * np.sin(2 * np.pi * f * 3.5 * tt)) * decay(n, 2.4) * adsr(n, .003, .2)
FIN = 19.5
for b in range(int(np.ceil(FIN / BAR))):
    st = b * BAR; root, nt = CH[b % 4]; n = int(BAR * SR) + int(.3 * SR)
    for m in nt: add(nappe, scie(note(m), n) * adsr(n, .25, .4) / 10, st)
    for q in range(8):
        s = st + q * B / 2
        if s >= FIN: break
        m = int(B / 2 * .8 * SR); tt = np.arange(m) / SR
        add(bas, np.sin(2 * np.pi * note(root - 12) * tt) * decay(m, 7) * adsr(m, .005, .04) * (.8 if q % 2 == 0 else .5), s)
# le filtre de la nappe : ouvert, puis fermé quand le réseau tombe (0,7 à 2,3 s), rouvert à son retour (16,7 à 17,7 s)
tt = np.arange(N) / SR
ouvert = np.interp(tt, [0, .7, 2.3, 16.7, 17.7, DUR], [1, 1, 0, 0, 1, 1])  # fondu entre deux filtrages
nappe_f = lp(nappe, 4800) * ouvert + lp(nappe, 650) * (1 - ouvert) * 1.6
# la batterie : présente au début, absente sans réseau, revenue avec lui
def charley():
    n = int(.05 * SR); return hp(bruit(n), 7000) * decay(n, 60)
def caisse():
    n = int(.18 * SR); return (lp(bruit(n), 6000) * .7 + np.sin(2 * np.pi * 190 * np.arange(n) / SR) * .4) * decay(n, 22)
s = 0.0
while s < FIN:
    for q in range(4):
        x = s + q * B
        present = x < 1.0 or x >= 16.7
        if present:
            add(dr, kick(45, 95, 8) * (.8 if q in (0, 2) else 0), x)
            if q in (1, 3): add(dr, caisse() * .35, x)
            for h in range(2): add(dr, charley() * .16, x + h * B / 2)
        elif q in (0, 2):
            add(dr, kick(42, 40, 10) * .3, x)  # un pouls étouffé, comme sous terre
    s += BAR
# la fiche qui s'ouvre (4,0 s), la note qui attend (11,0 s), la visite qui compte (14,0 s), la note envoyée (18,0 s)
for s, m in [(4.0, 76), (4.18, 83), (11.0, 71), (14.0, 79), (14.15, 83), (18.0, 83), (18.15, 88), (18.3, 91)]:
    add(fx, cloche(note(m), 1.8) * .4, s)
# les barres de la fin (19,5 s), puis le logo (20,7 s) : accord de mi mineur 9, large
n = int(.9 * SR); add(fx, lp(bruit(n), 2500) * adsr(n, .6, .2) * .25, 19.4)
n = int(2.4 * SR); tt2 = np.arange(n) / SR
add(fx, np.sin(2 * np.pi * (40 + 32 * np.exp(-tt2 * 11)) * tt2) * np.exp(-tt2 * 2.3) * .8, 20.7)
for m in (40, 52, 55, 59, 64, 66): add(fx, cloche(note(m + 12), 2.3, 1.2) * .28, 20.7)
mix = reverb(nappe_f, .5) * .5 + bas * .35 + reverb(dr, .1) * .5 + reverb(fx, .55) * .6
finir(mix, N, "musique-hors-reseau.wav")
