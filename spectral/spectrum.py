from . import windows
import numpy as np

def spectrum(x, fs, window='rect', sided='two', db=False):
    if sided not in ('two', 'single'):
        raise ValueError(f"Unknown sided '{sided}'. Choose 'two' or 'single'")
    N = len(x)
    w = windows._get_window(window, N)
    X = np.abs(np.fft.fft(x * w)) / np.sum(w)
    if sided=='two':
        X = np.fft.fftshift(X)
        f = np.fft.fftshift(np.fft.fftfreq(N, 1/fs))
    elif sided=='single':
        X = X[:N//2+1]
        X[1:-1] *= 2
        f = np.fft.rfftfreq(N, 1/fs)
    if db:
        X = 20*np.log10(X + 1e-12)
    return f, X

