# Musique originale de la vidéo kali « 6 354 sociétés ont changé de direction » (Short, 20 s).
# Ré majeur, 112 à la noire, progression ré, fa dièse mineur, sol, la ; marimba en synthèse FM, basse pulsée,
# claquements à partir des barres. Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 20.0; N = int(SR * DUR); BPM = 112; B = 60 / BPM; BAR = 4 * B
CH = [(50, [62, 66, 69]), (54, [61, 66, 69]), (55, [62, 67, 71]), (57, [61, 64, 69])]
mal = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); pad = np.zeros(N); fx = np.zeros(N)
def marimba(f, d=.6):
    n = int(d * SR); tt = np.arange(n) / SR
    m = np.sin(2 * np.pi * f * 4 * tt) * 2.2 * decay(n, 18)
    return np.sin(2 * np.pi * f * tt + m) * decay(n, 7) * adsr(n, .003, .05)
def nappe(notes, d, f):
    n = int(d * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        for det in (-.08, .09):
            x += np.sin(2 * np.pi * note(m) * 2 ** (det / 12) * tt) + .3 * np.sin(4 * np.pi * note(m) * tt)
    return lp(x, f) / len(notes) * adsr(n, .6, .7)
FIN = 16.7
s = 0.0; k = 0
while s < FIN:
    b = int(s // BAR); root, nt = CH[b % 4]
    motif = [nt[0], nt[2], nt[1] + 12, nt[2], nt[0] + 12, nt[2], nt[1], nt[2]]
    v = .55 if s < 3.4 else .8
    add(mal, marimba(note(motif[k % 8])) * v, s)
    s += B / 2; k += 1
for b in range(int(np.ceil(FIN / BAR))):
    st = b * BAR; root, nt = CH[b % 4]
    add(pad, nappe(nt, BAR + .6, 1400 if st < 8 else 2400), st)
    for q in range(8):
        if st + q * B / 2 >= FIN: break
        n = int(B / 2 * SR); tt = np.arange(n) / SR
        add(bas, np.sin(2 * np.pi * note(root - 12) * tt) * decay(n, 6) * adsr(n, .005, .03) * (0 if st + q * B / 2 < 1.0 else 1), st + q * B / 2)
def clap():
    n = int(.25 * SR); x = np.zeros(n)
    for o in (0, .011, .022): add_i = int(o * SR); x[add_i:] += hp(bruit(n - add_i), 1200) * decay(n - add_i, 30)
    return lp(x, 6000)
s = 3.4
while s < FIN:
    add(dr, kick() * .9, s)
    add(dr, clap() * .35, s + B)
    add(dr, hp(bruit(int(.05 * SR)), 8000) * decay(int(.05 * SR), 80) * .2, s + B / 2)
    s += 2 * B
# montée vers le rideau, puis l'impact et la cloche du logo
n = int(1.5 * SR); r = np.zeros(n); x = bruit(n)
for i in range(16):
    a, c = i * n // 16, (i + 1) * n // 16; r[a:c] = lp(x[a:c], 400 + 6000 * (i / 16) ** 2)
add(fx, r * (np.arange(n) / n) ** 2 * .35, FIN - 1.5)
n = int(3.2 * SR); tt = np.arange(n) / SR
add(fx, np.sin(2 * np.pi * (42 + 50 * np.exp(-tt * 14)) * tt) * np.exp(-tt * 2.6) * .9, FIN)
add(fx, nappe([62, 66, 69, 74], 3.2, 3000) * 1.8, FIN)
add(fx, marimba(note(86), 2.5) * .5, 17.3)
mix = reverb(mal, .5) * .5 + reverb(pad, .5) * .22 + bas * .32 + reverb(dr, .12) * .5 + reverb(fx, .4) * .6
finir(mix, N, "musique-direction.wav")
