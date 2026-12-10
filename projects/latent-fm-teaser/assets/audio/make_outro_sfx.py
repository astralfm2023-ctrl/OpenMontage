"""LATENT FM 15 s outro: procedural accents, frame-locked to hf-outro/index.html (mixed over the music bed).

Output: outro_sfx.wav (48 kHz stereo, 15 s)
  - brand motif A3 -> E4 -> C#5 at 0.55 / 0.75 / 0.95 s
  - node pings at 1.8 / 2.1 / 2.5 s
Deterministic (fixed seed).
"""
import sys
import wave

import numpy as np

SR = 48000
DUR = 15.0
n = int(SR * DUR)
L = np.zeros(n)
R = np.zeros(n)
rng = np.random.default_rng(880)


def hz(note_semitones_from_a4):
    return 440.0 * 2 ** (note_semitones_from_a4 / 12)


def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR)
    j = min(n, i + len(sig))
    seg = sig[: j - i] * gain
    L[i:j] += seg * np.sqrt(0.5 * (1 - pan))
    R[i:j] += seg * np.sqrt(0.5 * (1 + pan))


def bell(freq, dur, decay):
    t = np.arange(int(SR * dur)) / SR
    env = (1 - np.exp(-t / 0.004)) * np.exp(-t / decay)
    tone = np.sin(2 * np.pi * freq * t) + 0.28 * np.sin(2 * np.pi * freq * 2.01 * t) * np.exp(-t / (decay * 0.4)) \
        + 0.12 * np.sin(2 * np.pi * freq * 3.0 * t) * np.exp(-t / (decay * 0.25))
    return tone * env


def pad_note(freq, dur, attack, decay):
    t = np.arange(int(SR * dur)) / SR
    env = (1 - np.exp(-t / attack)) * np.exp(-t / decay)
    detune = [0.997, 1.0, 1.003]
    tone = sum(np.sin(2 * np.pi * freq * d * t + k) for k, d in enumerate(detune)) / 3
    tone += 0.35 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t / (decay * 0.5))
    return tone * env


def bandpass_noise(dur, f_start, f_end, q_start, q_end):
    """Time-varying band-pass via short-time FFT masking (no scipy)."""
    m = int(SR * dur)
    noise = rng.standard_normal(m)
    hop, win = 512, 2048
    out = np.zeros(m + win)
    w = np.hanning(win)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    for s in range(0, m - win, hop):
        k = s / max(1, m - win)
        fc = f_start * (f_end / f_start) ** k
        bw = fc / (q_start + (q_end - q_start) * k)
        mask = np.exp(-0.5 * ((freqs - fc) / bw) ** 2)
        spec = np.fft.rfft(noise[s:s + win] * w) * mask
        out[s:s + win] += np.fft.irfft(spec) * w
    out = out[:m]
    return out / (np.max(np.abs(out)) + 1e-9)


# brand motif under the wordmark reveal: A3 -> E4 -> C#5 at 0.55 / 0.75 / 0.95 s
for t0, semi, pan in [(0.55, -12, -0.25), (0.75, -5, 0.0), (0.95, 4, 0.25)]:
    add(bell(hz(semi), 4.0, 1.4), t0, pan=pan, gain=0.24)
    add(pad_note(hz(semi), 4.0, 0.06, 1.8), t0, pan=-pan, gain=0.10)

# soft amber node pings as the thread's decision nodes appear (~1.8 / 2.1 / 2.5 s)
for t0, semi, pan in [(1.8, 16, -0.64), (2.1, 19, -0.06), (2.5, 24, 0.62)]:
    add(bell(hz(semi), 1.6, 0.45), t0, pan=pan, gain=0.16)

# simple stereo early-reflection reverb for space
def reverb(x, taps):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR)
        y[k:] += x[:-k] * g
    return y


L = reverb(L, [(0.031, 0.35), (0.067, 0.25), (0.113, 0.18), (0.171, 0.12), (0.263, 0.08)])
R = reverb(R, [(0.037, 0.35), (0.059, 0.25), (0.127, 0.18), (0.181, 0.12), (0.241, 0.08)])

fo = np.clip((DUR - np.arange(n) / SR) / 0.5, 0, 1)
L, R = L * fo, R * fo

peak = max(np.max(np.abs(L)), np.max(np.abs(R)))
L, R = L / peak * 0.89, R / peak * 0.89
stereo = (np.stack([L, R], axis=1) * 32767).astype(np.int16)

out = sys.argv[1] if len(sys.argv) > 1 else "sfx.wav"
with wave.open(out, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(stereo.tobytes())
print("wrote", out)
