import numpy as np

def rect(N):
    return np.ones(N)

def hann(N):
    coeffs = [0.5, -0.5]
    n = np.arange(N)
    return coeffs[0] + coeffs[1] * np.cos((2*np.pi*n/(N-1)))

def hamming(N):
    coeffs = [0.54, -0.46]
    n = np.arange(N)
    return coeffs[0] + coeffs[1] * np.cos((2*np.pi*n/(N-1)))

def blackman_harris(N):
    coeffs = [0.35875, -0.48829, 0.14128, -0.01168]
    n = np.arange(N)
    w = np.zeros(N)
    for k in range(len(coeffs)):
        w += coeffs[k] * np.cos(2*np.pi*k*n/(N-1))
    return w

WINDOWS = {'rect': rect,
               'hann': hann,
               'hamming': hamming,
               'blackman_harris': blackman_harris}

def _get_window(name, N):
    try:
        return WINDOWS[name](N)
    except KeyError:
        raise ValueError(f"Unknown window '{name}'. Choose from: {list(WINDOWS)}") from None

def coherent_gain(w):
    return sum(w) / len(w)