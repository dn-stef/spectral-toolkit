import numpy as np
from spectral.spectrogram import spectrogram

def make_chirp(fs=8000, T=2.0, f_start=200, f_end=3000):
    t = np.arange(int(fs * T)) / fs
    phase = 2 * np.pi * (f_start * t + (f_end - f_start) / (2 * T) * t**2)
    return np.cos(phase), t

def test_spectrogram_shape():
    x, _ = make_chirp()
    nperseg = 256
    overlap = 0.5
    hop = int(nperseg * (1 - overlap))
    n_frames = (len(x) - nperseg) // hop + 1
    f, t, S = spectrogram(x, fs=8000, nperseg=nperseg, overlap=overlap)
    assert S.shape == (nperseg//2+1, n_frames), f"S shape: {S.shape}"
    assert len(f) == nperseg//2 + 1, f"f length: {len(f)}"
    assert len(t) == n_frames, f"t length: {len(t)}"

def test_chirp_frequency_progression():
    x, _ = make_chirp()
    f, t, S = spectrogram(x, fs=8000, nperseg=256, overlap=0.5)
    first_col_peak = f[np.argmax(S[:, 0])]
    last_col_peak = f[np.argmax(S[:, -1])]
    assert abs((first_col_peak - 200)) < 150, f"{first_col_peak} wrong value"
    assert abs((last_col_peak - 3000)) < 150, f"{last_col_peak} wrong value"
