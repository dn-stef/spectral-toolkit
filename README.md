# Spectral Toolkit
A small Python library for spectral analysis, built from first principles. Window functions, an amplitude-normalized spectrum, and a spectrogram are implemented directly 
rather than called from SciPy, and the window properties they depend on — sidelobe level, main lobe width, and scalloping loss — are measured and checked against published reference values.

The emphasis throughout is on verification: every number in the table below is produced by code in this repository and compared against an independent source.

---
### Window Measurements
We measure the peak sidelobe level (PSL), main lobe width (width) and scalloping loss (scallop) of four windows: Rectangular, Hann, Hamming and Blackman-Harris.

PSL is how far the tallest sidelobe sits below the main peak, in dB. Width is the null-to-null main lobe width, in bins. Scallop is the 
worst-case amplitude loss, occurring when a tone falls exactly halfway between two bin centres.
```
window                 PSL     ref   width     ref   scallop     ref
rect                -13.26   -13.3    2.00       2     -3.92   -3.92
hann                -31.47   -31.5    4.00       4     -1.42   -1.42
hamming             -42.67   -42.7    4.00       4     -1.75   -1.75
blackman_harris     -92.03   -92.0    8.00       8     -0.82   -0.83
```
*<sub>Reference values from F. J. Harris, "On the Use of Windows for Harmonic Analysis with the Discrete Fourier Transform", Proc. IEEE, vol. 66, no. 1, 1978.</sub>*

### Resolution vs Dynamic Range
Different windows serve different purposes, and here we can see an important one. Using a clean signal of two tones, we perform windowing with the rectangular 
and Blackman-Harris windows.

When the two tones are equal in amplitude and very close in frequency, the rectangular window performs much better (left panel). It resolves both peaks, while 
Blackman-Harris appears as a blob in the vicinity of the two tones, giving an ambiguous answer as to which frequency is being measured. This is due to the tones 
being very close in terms of bins, and Blackman-Harris having a much wider main lobe, so both fall inside it and merge into one.

On the other hand, with enough frequency separation and a large amplitude difference between the two tones, Blackman-Harris performs much better (right panel). 
The rectangular window fails to detect the weaker tone entirely, as its sidelobes leak enough energy to bury it.

![two-tone comparison](figures/two_tone.png)

### Scalloping Loss
The DFT, as its name suggests, is a discrete sampling function. When it samples a smooth continuous curve, samples land at bin centres. On-bin, a sample 
lands on the peak and we get its true amplitude. Off-bin, however, no sample lands on the peak: the nearest ones sit on the shoulders, so the tallest bin reads low. 
At `d=0.5` (halfway between bins) we are as far from the peak as possible, giving us the worst case. This is a direct result of sampling a continuous curve at fixed points.

In the figure below we can see how bad the amplitude loss is for each window depending on the separation factor `d` (bin offset).

![scalloping loss](figures/scalloping.png)

The reason each window behaves differently with regards to amplitude loss is the main lobe shape: a wider lobe is flatter at the top, so missing the exact peak costs less. 
Windows therefore don't only suppress sidelobes but also make off-bin amplitude readings more accurate.

Note that Hamming has a worse amplitude loss than Hann on the same signal, `-1.75 dB` against `-1.42 dB` respectively, despite both having 4-bin main lobes. Null-to-null width doesn't determine scalloping; the 
shape of the peak does.

### Time, Frequency, and Both
While performing Fourier analysis, we can get some information from plotting the signal in the time domain, and even more when we perform a Fourier transform and look at the spectrum of the signal. 
But a transformed signal plotted in the frequency domain loses its time component, so we cannot analyze how the different frequencies in the signal change over time. We can, however, create a 
spectrogram: a graph that combines frequency, amplitude and time.

Below is a signal whose frequency changes over time. The first graph is the signal plotted in time, where the frequency content is not directly readable. The second shows the frequency components, 
or rather the range of frequencies present in the signal, but not how they change over time, meaning a chirp sweeping downwards would produce an identical plot. In the third graph, a spectrogram, we can see 
which frequencies were active when, and at what amplitude, all at once.

![dashboard](figures/dashboard.png)

### Usage
Install the dependencies:
```
pip install -r requirements.txt
```
Compute an amplitude-normalized spectrum:
```python
import numpy as np
from spectral.spectrum import spectrum

fs, N = 1000, 1024
n = np.arange(N)
x = 0.3 * np.cos(2*np.pi*250*n/fs)      # on-bin tone, amplitude 0.3

f, X = spectrum(x, fs, window='hann', sided='single')
print(X.max())                           # 0.3, regardless of window or N
```
Run the scripts from the project root:
```
python -m scripts.measure_windows        # prints the table above
python -m scripts.two_tone               # writes figures/two_tone.png
python -m scripts.scalloping             # writes figures/scalloping.png
python -m scripts.dashboard              # writes figures/dashboard.png
```

### Project Structure
```
spectral-toolkit/
├── spectral/            the library — arrays in, numbers out, no plotting
│   ├── windows.py       rect, Hann, Hamming, Blackman-Harris
│   ├── spectrum.py      amplitude-normalized spectrum, one- or two-sided
│   ├── metrics.py       sidelobe level, main lobe width, scalloping loss
│   └── spectrogram.py   framed spectra over time
├── scripts/             each writes a figure or prints a table
├── tests/               pytest suite
└── figures/             generated output
```
### Tests
Run `pytest` from the project root. The suite covers window coefficients against SciPy, spectrum amplitude normalization, sidelobe levels against published values, and spectrogram output shape and time ordering.

### Background
**Bins.** The DFT (Discrete Fourier Transform) of an `N`-sample record (the block of samples handed to the transform) produces `N` outputs, called bins, spaced `fs/N` apart in 
frequency. Bin `k` corresponds to a sinusoid completing exactly `k` whole cycles across the record.

**The on-bin condition.** A tone at frequency `f0` completes `c = f0 * N / fs` cycles per record. When `c` is an integer, the tone sits exactly on a bin centre, and its energy lands in a single bin — every other bin falls on a null and reads zero. When `c` is not an integer, 
no bin sits on the tone, and energy spreads across the whole spectrum. This spreading is called spectral leakage.

**Why leakage is unavoidable.** Taking `N` samples of a longer signal is itself a multiplication: by one inside the record and zero outside it. That is a rectangular window, whether or not one is applied 
deliberately. Truncation is unavoidable, so leakage is unavoidable. What a window function changes is not whether energy leaks, but where it goes.

**The tradeoff.** Every window trades main lobe width against sidelobe level. A narrow main lobe resolves closely spaced tones but leaves high sidelobes that can bury a weak signal near a strong one. 
A wide main lobe suppresses those sidelobes but merges tones that sit close together. The rectangular window is one extreme — the narrowest main lobe and the highest sidelobes, at `−13.3 dB` — and 
Blackman-Harris the other, with four times the width and sidelobes at `−92 dB`. Neither is better in general; the right choice depends on whether the interfering signal is nearby and comparable, or 
distant and much stronger.

---

### License
MIT - see [LICENSE](LICENSE).
