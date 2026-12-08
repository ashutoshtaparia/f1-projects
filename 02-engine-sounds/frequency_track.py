import warnings
warnings.filterwarnings("ignore")  # hides the harmless WAV warning
import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt
from scipy.signal import medfilt

AUDIO = r"D:\F1 Projects\02-engine-sounds\The File.wav"
OUT_CSV = r"D:\F1 Projects\02-engine-sounds\results\frequency-track.csv"
OUT_PNG = r"D:\F1 Projects\02-engine-sounds\results\figure-1-frequency-vs-time.png"
STEP = 0.25   # seconds between measurements
SLICE = 0.5   # seconds per measurement

rate, data = wavfile.read(AUDIO)
if data.ndim > 1:
    data = data[:, 0]  # use the left channel
data = data.astype(float)
duration = len(data) / rate

times, freqs = [], []
t = SLICE / 2
while t + SLICE / 2 <= duration:
    start = int((t - SLICE / 2) * rate)
    end = int((t + SLICE / 2) * rate)
    chunk = data[start:end] * np.hanning(end - start)
    spectrum = np.abs(np.fft.rfft(chunk))
    f = np.fft.rfftfreq(len(chunk), 1 / rate)
    band = (f >= 250) & (f <= 650)
    peak = f[band][np.argmax(spectrum[band])]
    times.append(t)
    freqs.append(peak)
    t += STEP

times = np.array(times)
freqs = np.array(freqs)
rpm = freqs * 20

np.savetxt(OUT_CSV, np.column_stack([times, freqs, rpm]),
           delimiter=",", header="time_s,dominant_frequency_hz,estimated_rpm",
           comments="", fmt="%.2f")

rpm_clean = medfilt(rpm, kernel_size=5)

plt.figure()
plt.plot(times, rpm_clean)
plt.xlabel("Time (s)")
plt.ylabel("Estimated RPM")
plt.title("Engine RPM through Hadjar's Abu Dhabi pole lap")
plt.grid(True)
plt.savefig(r"D:\F1 Projects\02-engine-sounds\results\figure-2-frequency-vs-time-cleaned.png", dpi=150)

# gear shifts = sudden drops in RPM
for i in range(1, len(rpm_clean)):
    if rpm_clean[i - 1] - rpm_clean[i] > 800:
        print(f"Possible gear shift near {times[i]:.2f} s: {rpm_clean[i-1]:.0f} -> {rpm_clean[i]:.0f} RPM")