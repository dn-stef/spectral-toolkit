from spectral.windows import WINDOWS
from spectral.metrics import peak_sidelobe_level, main_lobe_width, scalloping_loss

REFERENCE = {
    'rect':            (-13.3, 2, -3.92),
    'hann':            (-31.5, 4, -1.42),
    'hamming':         (-42.7, 4, -1.75),
    'blackman_harris': (-92.0, 8, -0.83),
}

def measure_all(N=1024):
    print(f"{'window':<18}{'PSL':>8}{'ref':>8}{'width':>8}{'ref':>8}{'scallop':>10}{'ref':>8}")
    for name in REFERENCE:
        w = WINDOWS[name](N)
        psl_ref, width_ref, scallop_ref = REFERENCE[name]
        psl = peak_sidelobe_level(w)
        width = main_lobe_width(w)
        scallop = scalloping_loss(name, 0.5)
        print(f'{name:<18}{psl:>8.2f}{psl_ref:>8.1f}{width:>8.2f}{width_ref:>8}{scallop:>10.2f}{scallop_ref:>8.2f}')

    
if __name__ == '__main__':
    measure_all()