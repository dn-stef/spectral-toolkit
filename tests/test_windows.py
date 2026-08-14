from spectral.windows import WINDOWS
from scipy.signal import get_window
import numpy as np

SCIPY_NAMES = {'rect': 'boxcar', 'hann': 'hann',
               'hamming': 'hamming', 'blackman_harris': 'blackmanharris'}

def test_matches_scipy():
    N = 64
    for my_name in SCIPY_NAMES:
        my_window = WINDOWS[my_name](N)
        scipy_window = get_window(SCIPY_NAMES[my_name], N, fftbins=False)
        assert np.allclose(my_window, scipy_window), f"{my_name} does not match scipy"

def test_hann_endpoints():
    N = 64
    hann_window = WINDOWS['hann'](N)
    assert abs(hann_window[0]) < 1e-12 and abs(hann_window[-1]) < 1e-12, f"Endpoint values are non-zero"