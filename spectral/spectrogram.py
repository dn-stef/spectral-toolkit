from .spectrum import spectrum
import numpy as np

def spectrogram(x, fs, nperseg, overlap=0.5, window='hann', db=True):
    if not 0 <= overlap < 1:
        raise ValueError(f"overlap must be in [0, 1), got {overlap}")
    if nperseg > len(x):
        raise ValueError(f"nperseg ({nperseg}) exceeds signal length ({len(x)})")
    hop = int(nperseg * (1 - overlap))
    n_frames = (len(x) - nperseg) // hop + 1
    columns = []
    for frame in range(n_frames):
        f, X = spectrum(x[frame*hop:frame*hop+nperseg], fs, window=window, sided='single')
        columns.append(X)
    S = np.array(columns).T
    t = (np.arange(n_frames) * hop + nperseg/2) / fs
    if db:
        S = 20*np.log10(S + 1e-12)

    return f, t, S