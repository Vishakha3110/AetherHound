
def detect_anomalies(signal, threshold=1.0):
    """Detect unusually high signal values."""
    anomalies = []

    for index, value in enumerate(signal):
        if abs(value) > threshold:
            anomalies.append((index, value))

    return anomalies


if __name__ == "__main__":
    test_signal = [0.2, 0.3, 0.4, 2.5, 0.5, 1.8, 0.2]

    results = detect_anomalies(test_signal)

    print("AETHERHOUND ANOMALY DETECTOR")
    print("--------------------------------")

    if results:
        print("Unusual signals detected!")

        for index, value in results:
            print("Position:", index, "| Signal value:", value)
    else:
        print("No unusual signals detected.")

    print("--------------------------------")
    print("Detection completed!")
