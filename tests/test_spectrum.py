import numpy as np
from spectral.windows import WINDOWS
from spectral.spectrum import spectrum

def make_tone(A=0.3, N=1024, fs=1000):
    k = N // 4
    f0 = k * fs / N
    n = np.arange(N)
    x = A * np.cos(2*np.pi*n*f0/fs)
    return x, fs, A

def test_amplitude_normalization():
    x, fs, A = make_tone()
    for name in WINDOWS:
        _, X = spectrum(x, fs, window=name, sided='single')
        assert abs(X.max() - A) < 1e-3, f"{name}: amplitude doesn't match"

def test_two_sided_halves():
    x, fs, A = make_tone()
    for name in WINDOWS:
        _, X = spectrum(x, fs, window=name, sided='two')
        assert abs(X.max() - A/2) < 1e-3, f"{name}: amplitude doesn't match"