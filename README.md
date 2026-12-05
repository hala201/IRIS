# IRIS

## Feature Extraction
### EOG Feature Extraction
Electrooculography (EOG) records the corneo-retinal potential, and raw signals are typically band-pass filtered (~0.1–20 Hz) to remove drift and noise before analysis.
Common features include time-domain measures (peak amplitude, slope, duration, velocity) for detecting saccades, blinks, and fixations from horizontal and vertical channels.
Frequency-domain (PSD, band power) and time-frequency (wavelet coefficients) features, plus statistical descriptors like variance and kurtosis, feed classifiers such as SVMs or CNNs.
 