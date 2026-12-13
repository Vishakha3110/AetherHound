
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

from ml_anomaly_detector import (
    detect_ml_anomalies,
    calibrate_threshold
)

print("====================================")
print("       AETHERHOUND DETECTOR")
print("====================================")

# Generate signals
# Generate signals
rf_data = generate_rf_signal()
acoustic_data = generate_acoustic_signal()

# Generate normal signals for ML calibration
normal_rf = generate_rf_signal(
    samples=1000,
    include_anomalies=False
)

normal_acoustic = generate_acoustic_signal(
    samples=1000,
    include_anomalies=False
)

# Calculate ML thresholds
rf_threshold = calibrate_threshold(normal_rf)
acoustic_threshold = calibrate_threshold(normal_acoustic)

print("\nML thresholds calibrated!")
print("RF threshold:", rf_threshold)
print("Acoustic threshold:", acoustic_threshold)

# Traditional anomaly detection
rf_anomalies = detect_anomalies(rf_data)
acoustic_anomalies = detect_anomalies(acoustic_data)

# Machine Learning anomaly detection
rf_ml_anomalies = detect_ml_anomalies(
    rf_data,
    rf_threshold
)

acoustic_ml_anomalies = detect_ml_anomalies(
    acoustic_data,
    acoustic_threshold
)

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

print("RF traditional anomalies:", len(rf_anomalies))
print("Acoustic traditional anomalies:", len(acoustic_anomalies))

print("\n========== MACHINE LEARNING RESULTS ==========")

print("RF ML anomalies:", len(rf_ml_anomalies))
print("Acoustic ML anomalies:", len(acoustic_ml_anomalies))

print("\nRF ML details:", rf_ml_anomalies)
print("Acoustic ML details:", acoustic_ml_anomalies)

# Generate existing reports and logs
generate_report(rf_anomalies, acoustic_anomalies)

export_csv_report(rf_anomalies, acoustic_anomalies)

log_anomalies(rf_anomalies, acoustic_anomalies)

print("\nRF frequency values:", len(rf_frequencies))
print("Acoustic frequency values:", len(audio_frequencies))

if rf_anomalies or rf_ml_anomalies:
    print("\nWARNING: Unusual RF signals detected!")

if acoustic_anomalies or acoustic_ml_anomalies:
    print("WARNING: Unusual acoustic signals detected!")

print("\nOpening signal graphs...")

# Display filtered signals
visualize_signals(rf_filtered, acoustic_filtered)

print("\n====================================")
print("AETHERHOUND ANALYSIS COMPLETED")
print("====================================")
