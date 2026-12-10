# Outils communs des musiques kali composées par code (aucun son extérieur).
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
rng = np.random.default_rng(11)
def note(n): return 440 * 2 ** ((n - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), "low", output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), "high", output="sos"), x)
def add(buf, x, start):
    i = int(start * SR)
    if i >= len(buf) or i < 0: return
    j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i]
def decay(n, k): return np.exp(-np.arange(n) / SR * k)
def adsr(n, a, r):
    e = np.ones(n); A = max(int(a * SR), 1); R = int(r * SR)
    e[:A] = np.linspace(0, 1, A)
    if 0 < R < n: e[-R:] *= np.linspace(1, 0, R)
    return e
def kick(f0=48, f1=110, k=8):
    n = int(.45 * SR); tt = np.arange(n) / SR
    f = f0 + f1 * np.exp(-tt * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * k)
def bruit(n): return rng.uniform(-1, 1, n)
def reverb(x, wet, dur=1.4, k=3.5, f=5000):
    n = int(dur * SR); ir = lp(bruit(n) * decay(n, k), f); ir /= np.abs(ir).sum() ** .5 * 4
    return x + wet * fftconvolve(x, ir)[: len(x)]
def finir(mix, N, nom, fi=.4, fo=1.6):
    mix = hp(mix, 30)
    a, b = int(fi * SR), int(fo * SR)
    mix[:a] *= np.linspace(0, 1, a); mix[-b:] *= np.linspace(1, 0, b)
    mix = np.tanh(mix / np.abs(mix).max() * 1.15); mix = mix / np.abs(mix).max() * 10 ** (-1.5 / 20)
    st = np.stack([mix, np.roll(mix, int(.011 * SR)) * .98], axis=1)
    from scipy.io import wavfile
    wavfile.write(nom, SR, (st * 32767).astype(np.int16))
