import numpy as np
import matplotlib.pyplot as plt
from spectral.spectrum import spectrum
from spectral.spectrogram import spectrogram

def make_chirp(fs=8000, T=2.0, f_start=200, f_end=3000):
    """Linear FM chirp sweeping f_start to f_end over T seconds."""
    t = np.arange(int(fs * T)) / fs
    phase = 2 * np.pi * (f_start * t + (f_end - f_start) / (2 * T) * t**2)
    return np.cos(phase), t

def panel_time(ax, x, t):
    ax.plot(t, x, linewidth=0.5)
    ax.set_xlim(0, t[-1])
    ax.set_xlabel('time (s)')
    ax.set_ylabel('amplitude')
    ax.set_title('Time domain')

def panel_spectrum(ax, x, fs, window='hann'):
    f, X = spectrum(x, fs, window=window, sided='single', db=True)
    ax.plot(f, X, linewidth=0.8)
    ax.set_xlim(0, fs / 2)
    ax.set_ylim(-100, 5)
    ax.set_xlabel('frequency (Hz)')
    ax.set_ylabel('magnitude (dB)')
    ax.set_title(f'Spectrum ({window} window)')
    ax.grid(True, alpha=0.3)

def panel_spectrogram(ax, x, fs, nperseg=512, overlap=0.75, window='hann'):
    f, t, S = spectrogram(x, fs, nperseg=nperseg,
                          overlap=overlap, window=window, db=True)
    mesh = ax.pcolormesh(t, f, S, vmin=-80, vmax=0, shading='auto')
    ax.set_xlabel('time (s)')
    ax.set_ylabel('frequency (Hz)')
    ax.set_title(f'Spectrogram (nperseg={nperseg}, {int(overlap*100)}% overlap)')
    return mesh

def main():
    fs = 8000
    x, t = make_chirp(fs=fs)

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 10))
    panel_time(ax1, x, t)
    panel_spectrum(ax2, x, fs)
    mesh = panel_spectrogram(ax3, x, fs)
    fig.colorbar(mesh, ax=ax3, label='magnitude (dB)')

    fig.tight_layout()
    fig.savefig('figures/dashboard.png', dpi=150)

if __name__ == '__main__':
    main()