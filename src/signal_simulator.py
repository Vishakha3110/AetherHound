
import random
import math


def generate_rf_signal(samples=100, include_anomalies=True):
    """Generate simulated RF signal data."""
    signal = []

    for i in range(samples):
        value = random.uniform(0.1, 0.5)

        if include_anomalies and 40 <= i <= 45:
            value += 2.0

        signal.append(value)

    return signal


def generate_acoustic_signal(samples=100, include_anomalies=True):
    """Generate simulated acoustic signal data."""
    signal = []

    for i in range(samples):
        value = math.sin(i * 0.2) * 0.2

        if include_anomalies and 30 <= i <= 35:
            value += 1.0

        signal.append(value)

    return signal


if __name__ == "__main__":
    rf_data = generate_rf_signal()
    acoustic_data = generate_acoustic_signal()

    print("AETHERHOUND SIGNAL SIMULATOR")
    print("--------------------------------")
    print("RF samples generated:", len(rf_data))
    print("Acoustic samples generated:", len(acoustic_data))
    print("RF signal spike:", max(rf_data))
    print("Acoustic signal peak:", max(acoustic_data))
    print("--------------------------------")
    print("Simulation completed successfully!")
