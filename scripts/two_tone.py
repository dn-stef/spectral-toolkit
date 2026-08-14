import matplotlib.pyplot as plt
import numpy as np
from spectral.spectrum import spectrum

def panel_resolution(ax, N=1024, fs=1000):
    k = N // 4
    separation = 2.0
    n = np.arange(N)
    f1 = k * fs / N
    f2 = (k + separation) * fs / N
    x = np.cos(2*np.pi*f1*n/fs) + np.cos(2*np.pi*f2*n/fs)
    f, X = spectrum(x, fs, window='rect', sided='single', db=True)
    _, X_bh = spectrum(x, fs, window='blackman_harris', sided='single', db=True)
    ax.plot(f, X, label='rect')
    ax.plot(f, X_bh, label='blackman-harris')
    ax.set_xlim(f1 - 10*fs/N, f1 + 10*fs/N)
    ax.set_ylim(-100, 5)
    ax.set_xlabel('frequency (Hz)')
    ax.set_ylabel('magnitude (dB)')
    ax.legend()
    ax.set_title('2 bins apart, equal amplitude')

def panel_dynamic_range(ax, N=1024, fs=1000):
    k = N // 4 + 0.5
    separation = 5.0
    n = np.arange(N)
    f1 = k * fs / N
    f2 = (k + separation) * fs / N
    x = 1.0 * np.cos(2*np.pi*f1*n/fs) + 0.001 * np.cos(2*np.pi*f2*n/fs)
    f, X = spectrum(x, fs, window='rect', sided='single', db=True)
    _, X_bh = spectrum(x, fs, window='blackman_harris', sided='single', db=True)
    ax.plot(f, X, label='rect')
    ax.plot(f, X_bh, label='blackman-harris')
    ax.set_xlim(f1 - 20*fs/N, f1 + 20*fs/N)
    ax.set_ylim(-100, 5)
    ax.set_xlabel('frequency (Hz)')
    ax.set_ylabel('magnitude (dB)')
    ax.legend()
    ax.set_title('5 bins apart, 60 dB amplitude difference')

def main():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    panel_resolution(ax1)
    panel_dynamic_range(ax2)
    fig.tight_layout()
    fig.savefig('figures/two_tone.png', dpi=150)


if __name__ == '__main__':
    main()