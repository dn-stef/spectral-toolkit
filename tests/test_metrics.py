from spectral.windows import WINDOWS
from spectral.metrics import peak_sidelobe_level, scalloping_loss

EXPECTED_PSL = {'rect': -13.3,
                'hann': -31.5,
                'hamming': -42.7,
                'blackman_harris': -92.0}

def test_sidelobe_level():
    N = 1024
    for name in WINDOWS:
        w = WINDOWS[name](N)
        psl = peak_sidelobe_level(w)
        assert abs(psl - EXPECTED_PSL[name]) < 0.2, f"{name}: {psl:.2f} vs expected {EXPECTED_PSL[name]}"

def test_scalloping_bounds():
    for name in WINDOWS:
        assert abs(scalloping_loss(name, 0.0)) < 1e-9, f"{name} on-bin loss nonzero"