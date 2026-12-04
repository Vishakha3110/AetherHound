from datetime import datetime


def generate_report(rf_anomalies, acoustic_anomalies):

    print("\n========== AETHERHOUND ANOMALY REPORT ==========")

    print("Date and Time:", datetime.now())

    print("\nRF Anomalies Detected:", len(rf_anomalies))
    print("Acoustic Anomalies Detected:", len(acoustic_anomalies))

    print("\nRF Anomaly Values:")
    print(rf_anomalies)

    print("\nAcoustic Anomaly Values:")
    print(acoustic_anomalies)

    print("\n===============================================")