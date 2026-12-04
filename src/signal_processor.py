
import numpy as np
from scipy.signal import butter, filtfilt


def filter_signal(signal, cutoff=10, sampling_rate=100):
    """Remove unwanted high-frequency noise."""

    nyquist = sampling_rate / 2
    normal_cutoff = cutoff / nyquist

    b, a = butter(4, normal_cutoff, btype="low")

    filtered_signal = filtfilt(b, a, signal)

    return filtered_signal


def perform_fft(signal, sampling_rate=100):
    """Calculate frequency components using FFT."""

    signal_array = np.array(signal)

    fft_result = np.fft.rfft(signal_array)

    frequencies = np.fft.rfftfreq(
        len(signal_array),
        d=1 / sampling_rate
    )

    magnitude = np.abs(fft_result)

    return frequencies, magnitude


if __name__ == "__main__":

    test_signal = np.random.normal(0, 1, 100)

    filtered = filter_signal(test_signal)

    frequencies, magnitude = perform_fft(filtered)

    print("AETHERHOUND SIGNAL PROCESSOR")
    print("--------------------------------")
    print("Original samples:", len(test_signal))
    print("Filtered samples:", len(filtered))
    print("FFT frequency values:", len(frequencies))
    print("Signal filtering completed!")
    print("FFT analysis completed!")
    print("--------------------------------")
