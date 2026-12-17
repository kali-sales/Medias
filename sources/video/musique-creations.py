# Musique originale du Short kali « 12 001 créations en sept jours » (semaine du 21 décembre 2026, 20,5 s).
# Si bémol majeur, 100 à la noire, progression si bémol, sol mineur, mi bémol, fa ; cordes pincées en synthèse
# Karplus-Strong, basse en sinus, grosse caisse douce et claquements de doigts ; une montée d'arpège pendant le compteur,
# une note par cercle qui éclôt. Aucun échantillon extérieur.
import numpy as np
from musique_commun import *
DUR = 20.5; N = int(SR * DUR); BPM = 100; B = 60 / BPM; BAR = 4 * B
CH = [(46, [58, 62, 65, 70]), (43, [58, 62, 67, 70]), (39, [58, 63, 67, 70]), (41, [57, 60, 65, 69])]
pl = np.zeros(N); bas = np.zeros(N); dr = np.zeros(N); fx = np.zeros(N)
def pince(f, d, brillance=.5):
    # Karplus-Strong : un bruit court qui circule dans une ligne à retard filtrée
    n = int(d * SR); P = max(2, int(SR / f)); buf = lp(bruit(P), 2000 + 6000 * brillance)
    out = np.zeros(n); x = np.concatenate([buf, np.zeros(n)])
    for i in range(P, n + P):
        x[i] = .996 * .5 * (x[i - P] + x[i - P + 1])
    out = x[P:n + P]
    return out * adsr(n, .002, .12)
FIN = 16.2
for b in range(int(np.ceil(FIN / BAR))):
    st = b * BAR; root, nt = CH[b % 4]
    for q in range(8):  # croches en arpège, à partir du deuxième temps du compteur
        s = st + q * B / 2
        if s >= FIN: break
        add(pl, pince(note(nt[(q * 3) % 4] + (12 if q % 4 == 3 else 0)), 1.0, .4) * (.55 if q % 2 else .8), s)
    for pos in (0, 1.5, 2, 3.5):
        s = st + pos * B
        if s >= FIN or s < 0.4: continue
        n = int(B * .9 * SR); tt = np.arange(n) / SR
        add(bas, np.sin(2 * np.pi * note(root - 12 + (7 if pos == 3.5 else 0)) * tt) * decay(n, 4) * adsr(n, .01, .06), s)
def claque():
    n = int(.12 * SR); return lp(hp(bruit(n), 1200), 5000) * decay(n, 38)
s = 0.4
while s < FIN:
    add(dr, kick(46, 80, 9) * .7, s); add(dr, kick(46, 80, 9) * .45, s + 2 * B + B / 2)
    if s > 4: add(dr, claque() * .35, s + B); add(dr, claque() * .35, s + 3 * B)
    s += BAR
# le compteur (0,4 à 4,0 s) : un arpège qui monte sur deux octaves
for i in range(16):
    m = [58, 62, 65, 70][i % 4] + 12 * (i // 4)
    add(fx, pince(note(m), .6, .8) * .35, 0.4 + i * 3.6 / 16)
# les cercles qui éclosent : Paris, puis les cinq autres villes
for s, m in [(5.5, 70), (8.1, 74), (8.42, 77), (8.74, 79), (9.06, 82), (9.38, 86)]:
    add(fx, pince(note(m), 1.2, .9) * .55, s)
# la fiche qui prend la tête (12,2 s) et la raison (14,0 s)
add(fx, pince(note(82), 1.4, .9) * .5, 12.2); add(fx, pince(note(89), 1.6, .9) * .45, 12.35)
add(fx, pince(note(77), 1.2, .7) * .35, 14.0)
# les volets (16,2 s) : un souffle ; le logo (17,1 s) : l'accord de si bémol, ample
n = int(.9 * SR); add(fx, lp(bruit(n), 3000) * adsr(n, .5, .3) * .25, 16.0)
n = int(3.4 * SR); tt = np.arange(n) / SR
add(fx, np.sin(2 * np.pi * (38 + 30 * np.exp(-tt * 10)) * tt) * np.exp(-tt * 2.2) * .8, 17.1)
for m in (46, 58, 62, 65, 70, 74): add(fx, pince(note(m), 3.4, .5) * .4, 17.1 + (m - 46) * .004)
mix = reverb(pl, .4) * .38 + bas * .4 + reverb(dr, .08) * .55 + reverb(fx, .5) * .6
finir(mix, N, "musique-creations.wav")
