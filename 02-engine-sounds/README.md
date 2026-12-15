# Project 2: Engine Sound Analysis: Reading RPM from Audio

## Objective
To see how fast a Formula 1 engine is spinning just by listening to it. The sound taken is from Isack Hadjar's pole lap at the 2026 Abu Dhabi Grand Prix, from the official Formula 1 YouTube channel, and the RPM is estimated from the sound and the gear shifts are also identified.

## Method
I opened the audio in Audacity 4.0 first to look at the spectrogram. Audacity 4.0 does not have Plot Spectrum in the Analyse or Tools menu, so the frequency measurements were done in Python instead (frequency.py), using NumPy and SciPy.

The engine is a V6 four-stroke, which fires three times in one revolution, so RPM = frequency × 20, where frequency is the engine's main frequency in Hz. We call it the firing frequency.

I tested six steady slices that were 6.25, 12.0, 18.0, 25.0, 35.0 and 50.0 seconds, all 0.5 seconds long. The three loudest peaks were checked in every slice, because the harmonics of the engine note are sometimes louder than the note itself.

Then the whole 112.3-second clip was tracked in 0.5-second windows every 0.25 seconds, and a 5-point median filter was used to remove one-off spikes. Gear shifts were flagged wherever the RPM dropped by more than 800.

The 3rd harmonic was used to check the real note in the slices where the loudest peak was a harmonic.

## Result
The six steady slices gave engine speeds between 7,160 and 7,760 RPM: 378 Hz and 7,560 RPM at 6.25 s, 358 Hz and 7,160 RPM at 12.0 s, 388 Hz and 7,760 RPM at 18.0 s, 380 Hz and 7,600 RPM at 25.0 s, 374 Hz and 7,480 RPM at 35.0 s and 372 Hz and 7,440 RPM at 50.0 s.

In two slices the loudest peak was a harmonic, not the real note. At 18 seconds the loudest peak was 1,162 Hz, which is 3 × 388 Hz, so the real note was 388 Hz. At 50 seconds the loudest was 1,394 Hz, and the real note was 372 Hz, confirmed by its 3rd harmonic at 1,114 Hz.

Across the whole clip 21 candidate gear shifts were found. The clear ones are in the last part of the clip (85–112 seconds), where the engine goes up to 12,440 RPM: 10,600 to 8,200 RPM at 89.25 s, 11,680 to 7,400 RPM at 95.00 s, 12,440 to 7,280 RPM at 97.00 s and 12,120 to 9,800 RPM at 103.50 s.

The graph and the tables are in the results folder.

## Limitation
This is an estimate from sound, not telemetry. In a real sound recording, wind noise and tyre noise are present, the harmonics can be louder than the note itself, and the tracker loses the note for a moment sometimes, which shows up as repeated drops to about 5,300 RPM. Also the clip is 112.3 seconds long, longer than a flying lap of about 82 seconds, so it includes the out-lap and slowdown too. The six steady readings also sit in a narrow band (7,160–7,760 RPM), which is less variation than a full lap should show. The results achieved are hence an approximate estimate of engine speed, not a true measure of actual RPM.
