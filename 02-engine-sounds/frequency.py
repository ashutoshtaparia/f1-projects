import numpy as np
from scipy.io import wavfile

AUDIO = r"D:\F1 Projects\02-engine-sounds\The File.wav"
TIMES = [6.25, 12.0, 18.0, 25.0, 35.0, 50.0]  # seconds, middle of each 0.5 s slice
SLICE = 0.5  # seconds per measurement

rate, data = wavfile.read(AUDIO)
if data.ndim > 1:
    data = data[:, 0]  # use the left channel
data = data.astype(float)

import warnings
warnings.filterwarnings("ignore")  # hides the harmless WAV warning
from scipy.signal import find_peaks

print("Sample rate:", rate, "Hz")
for t in TIMES:
    start = int((t - SLICE / 2) * rate)
    end = int((t + SLICE / 2) * rate)
    chunk = data[start:end] * np.hanning(end - start)
    spectrum = np.abs(np.fft.rfft(chunk))
    freqs = np.fft.rfftfreq(len(chunk), 1 / rate)
    band = (freqs >= 100) & (freqs <= 3000)
    f = freqs[band]
    s = spectrum[band]
    peaks, _ = find_peaks(s, distance=5)
    top = peaks[np.argsort(s[peaks])[-3:]][::-1]
    print(f"\n{t} s — top 3 peaks:")
    for p in top:
        print(f"  {f[p]:.1f} Hz  ->  {f[p] * 20:.0f} RPM if it were the fundamental")