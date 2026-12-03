# Musique originale composée par code pour la vidéo kali « Une nuit, un secteur à jour ».
# Aucun échantillon extérieur : tout est synthétisé ici, donc libre de droits.
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
DUR = 23.5
BPM = 96
BEAT = 60 / BPM
N = int(SR * DUR)
t_all = np.arange(N) / SR
rng = np.random.default_rng(7)

def note(n):  # numéro MIDI vers fréquence
    return 440 * 2 ** ((n - 69) / 12)

def env(n, a, d, s=0.0, r=0.0, hold=None):
    """Enveloppe ADSR simple sur n échantillons."""
    e = np.ones(n)
    A, D, R = int(a * SR), int(d * SR), int(r * SR)
    A = max(A, 1)
    e[:A] = np.linspace(0, 1, A)
    if D > 0:
        e[A:A + D] = np.linspace(1, s, min(D, max(n - A, 0)))[:len(e[A:A + D])]
        e[A + D:] = s
    if R > 0 and n > R:
        e[-R:] *= np.linspace(1, 0, R)
    return e

def lp(x, f, order=2):
    return sosfilt(butter(order, f / (SR / 2), "low", output="sos"), x)

def hp(x, f, order=2):
    return sosfilt(butter(order, f / (SR / 2), "high", output="sos"), x)

def add(buf, x, start):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i]

pad = np.zeros(N); pluck = np.zeros(N); drums = np.zeros(N); fx = np.zeros(N); bass = np.zeros(N)

# Progression : la mineur, fa, do, sol (la nuit), puis do, sol, la mineur, fa (le matin)
BAR = 4 * BEAT
chords = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [55, 60, 64]), (55, [55, 59, 62])]

# Nappe : scies désaccordées, filtrées, attaque lente
def pad_chord(notes, length, bright):
    n = int(length * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        for det in (-0.12, 0.0, 0.11):
            f = note(m + 12) * 2 ** (det / 12)
            ph = (tt * f + rng.random()) % 1.0
            x += 2 * ph - 1
    x = lp(x, bright, 2) / (len(notes) * 3)
    return x * env(n, 0.9, 0.0, 1.0, 0.8)

nbars = int(np.ceil(DUR / BAR))
for b in range(nbars):
    start = b * BAR
    root, notes = chords[b % 4]
    bright = 900 if start < 15 else 2200
    if 12 <= start < 15:
        bright = 600
    add(pad, pad_chord(notes, BAR + 0.8, bright), start)
    # basse douce
    nb = int(BAR * SR); tt = np.arange(nb) / SR
    bs = np.sin(2 * np.pi * note(root - 12) * tt) * env(nb, 0.05, 0.4, 0.6, 0.3)
    add(bass, bs * (0.0 if start < 2 else 1.0), start)

# Arpège en croches : une corde pincée (Karplus-Strong)
def ks(f, length, damp=0.996):
    n = int(length * SR); period = int(SR / f)
    buf = rng.uniform(-1, 1, period); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % period]
        buf[i % period] = damp * 0.5 * (buf[i % period] + buf[(i + 1) % period])
    return lp(out, 4000)

step = BEAT / 2
k = 0
s = 2.0
while s < 20.3:
    b = int(s // BAR); root, notes = chords[b % 4]
    seq = [notes[0] + 12, notes[1] + 12, notes[2] + 12, notes[1] + 24]
    m = seq[k % 4]
    vel = 0.5 if 12 <= s < 15 else 0.8
    add(pluck, ks(note(m), 0.9) * vel, s)
    s += step; k += 1

# Batterie légère à partir du matin (15 s) : grosse caisse douce et charleston
def kick():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    f = 45 + 75 * np.exp(-tt * 25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)

def hat():
    n = int(0.08 * SR)
    return hp(rng.uniform(-1, 1, n), 7000) * np.exp(-np.arange(n) / SR * 60)

s = 15.0
while s < 20.3:
    add(drums, kick() * 0.9, s)
    add(drums, hat() * 0.25, s + BEAT / 2)
    s += BEAT

# Montée avant le logo (18,6 à 20,45 s) : souffle qui s'ouvre
n = int(1.85 * SR); tt = np.arange(n) / SR
noise = rng.uniform(-1, 1, n)
segs = 20; riser = np.zeros(n)
for i in range(segs):
    a, b2 = i * n // segs, (i + 1) * n // segs
    riser[a:b2] = lp(noise[a:b2], 300 + 7000 * (i / segs) ** 2)
riser *= (tt / tt[-1]) ** 2
add(fx, riser * 0.35, 18.6)

# L'impact du logo (20,45 s) : accord plein et grave profond
hit_t = 20.45
n = int(3.0 * SR); tt = np.arange(n) / SR
boom = np.sin(2 * np.pi * (40 + 40 * np.exp(-tt * 12)) * tt) * np.exp(-tt * 2.5)
add(fx, boom * 0.9, hit_t)
chord_hit = pad_chord([57, 60, 64, 69], 3.0, 3000) * 1.6
add(fx, chord_hit * env(len(chord_hit), 0.01, 0.0, 1.0, 1.5), hit_t)
add(fx, ks(note(81), 2.5, 0.998) * 0.6, hit_t)

# Réverbération : réponse impulsionnelle de bruit qui décroît
ir_n = int(1.6 * SR)
ir = rng.uniform(-1, 1, ir_n) * np.exp(-np.arange(ir_n) / SR * 3.2)
ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 4
def rev(x, wet):
    return x + wet * fftconvolve(x, ir)[: len(x)]

mix = (rev(pad, 0.5) * 0.28 + rev(pluck, 0.6) * 0.45 + bass * 0.3 +
       rev(drums, 0.15) * 0.5 + rev(fx, 0.4) * 0.6)
mix = hp(mix, 30)
# nuances : plus calme pendant « vous dormez », plein au matin
auto = np.ones(N)
auto *= np.interp(t_all, [0, 11.6, 12.4, 14.6, 15.2, 30], [1, 1, 0.55, 0.55, 1, 1])
mix *= auto
# fondu d'entrée et de sortie
fi, fo = int(0.6 * SR), int(1.6 * SR)
mix[:fi] *= np.linspace(0, 1, fi); mix[-fo:] *= np.linspace(1, 0, fo)
# normalisation douce : crête à -1 dBFS
mix = np.tanh(mix / np.abs(mix).max() * 1.2)
mix = mix / np.abs(mix).max() * 10 ** (-1 / 20)
st = np.stack([mix, np.roll(mix, int(0.012 * SR)) * 0.98], axis=1)
wavfile.write("musique.wav", SR, (st * 32767).astype(np.int16))
print("ok", round(20 * np.log10(np.sqrt((mix ** 2).mean())), 1), "dBFS RMS")
