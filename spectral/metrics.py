import numpy as np
from .spectrum import spectrum

def _window_response(w, oversample=32):
    w_padded = np.concatenate([w, np.zeros(len(w) * (oversample -1))])
    W = np.fft.fftshift(np.abs(np.fft.fft(w_padded)))
    W /= W.max()
    W_db = 20*np.log10(W + 1e-12)

    return W_db

def side_null_finder(X):
    center_index = np.argmax(X)
    left_null_index, right_null_index = None, None
    j = 0
    k = 0
    while left_null_index is None:
            if X[center_index-j] > X[center_index-1-j]:
                j += 1
                if j > len(X) // 2:
                    raise RuntimeError("Main lobe null not found")
            else:
                left_null_index = center_index -j
    while right_null_index is None:
        if X[center_index+k] > X[center_index+1+k]:
            k += 1
            if k > len(X) // 2:
                raise RuntimeError("Main lobe null not found")
        else:
            right_null_index = center_index +k
    return left_null_index, right_null_index

def peak_sidelobe_level(w, oversample=32):
    W = _window_response(w, oversample)
    left_null_index, right_null_index = side_null_finder(W)
    return max(W[:left_null_index].max(), W[right_null_index:].max())

def main_lobe_width(w, oversample=32):
    W = _window_response(w, oversample)
    left_null_index, right_null_index = side_null_finder(W)
    return (right_null_index - left_null_index) / oversample

def scalloping_loss(window_name, d, N=1024, fs=1000):
    A = 1.0
    k = N // 4
    f0 = (k + d) * fs / N
    n = np.arange(N)
    x = A * np.cos(2*np.pi*f0*n/fs)
    f, X = spectrum(x, fs, window=window_name, sided='single')
    return 20*np.log10(X.max() / A)
