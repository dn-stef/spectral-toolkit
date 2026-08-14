import numpy as np
from spectral.windows import WINDOWS
from spectral.metrics import scalloping_loss
import matplotlib.pyplot as plt

def plot_scalloping(ax):
    d = np.linspace(0, 0.5, 51)
    for name in WINDOWS:
        losses = []
        for i in d:
            losses.append(scalloping_loss(name, d=i))
        ax.plot(d, losses, label=name)
    ax.set_title('Scalloping loss vs bin offset')
    ax.set_xlabel('offset from bin centre (bins)')
    ax.set_ylabel('amplitude loss (dB)')
    ax.legend()
    ax.grid(True, alpha=0.3)

def main():
    fig, ax = plt.subplots(figsize=(7,5))
    plot_scalloping(ax)
    fig.tight_layout()
    fig.savefig('figures/scalloping.png', dpi=150)

if __name__ == '__main__':
    main()