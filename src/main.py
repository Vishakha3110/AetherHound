
from signal_simulator import (
    generate_rf_signal,
    generate_acoustic_signal
)

from anomaly_report import generate_report
from anomaly_detector import detect_anomalies

from signal_processor import (
    filter_signal,
    perform_fft
)

from signal_visualizer import visualize_signals
from csv_report import export_csv_report
from anomaly_logger import log_anomalies


print("====================================")
print("       AETHERHOUND DETECTOR")
print("====================================")

# Generate signals
rf_data = generate_rf_signal()
acoustic_data = generate_acoustic_signal()

print("\nRF monitoring started.")
print("Acoustic monitoring started.")

# Detect anomalies in original signals
rf_anomalies = detect_anomalies(rf_data)
acoustic_anomalies = detect_anomalies(acoustic_data)

# Filter signals
rf_filtered = filter_signal(rf_data)
acoustic_filtered = filter_signal(acoustic_data)

print("\nSignal filtering completed!")

# Perform FFT analysis
rf_frequencies, rf_magnitude = perform_fft(rf_filtered)
audio_frequencies, audio_magnitude = perform_fft(
    acoustic_filtered
)

print("RF FFT analysis completed!")
print("Acoustic FFT analysis completed!")

# Display results
print("\n========== DETECTION RESULTS ==========")

print("RF anomalies:", len(rf_anomalies))
print("Acoustic anomalies:", len(acoustic_anomalies))
generate_report(rf_anomalies, acoustic_anomalies)
export_csv_report(rf_anomalies, acoustic_anomalies)
log_anomalies(rf_anomalies, acoustic_anomalies)

print("RF frequency values:", len(rf_frequencies))
print("Acoustic frequency values:", len(audio_frequencies))

if rf_anomalies:
    print("\nWARNING: Unusual RF signals detected!")

if acoustic_anomalies:
    print("WARNING: Unusual acoustic signals detected!")

print("\nOpening signal graphs...")

# Display filtered signals
visualize_signals(rf_filtered, acoustic_filtered)

print("\n====================================")
print("AETHERHOUND ANALYSIS COMPLETED")
print("====================================")
