
import torch

from autoencoder import Autoencoder


# Load trained model
def load_model():

    model = Autoencoder(input_size=10)

    model.load_state_dict(
        torch.load(
            "models/aetherhound_autoencoder.pth",
            map_location="cpu",
            weights_only=True
        )
    )

    model.eval()

    return model


# Calculate reconstruction errors
def calculate_errors(signal):

    usable_length = (len(signal) // 10) * 10
    signal = signal[:usable_length]

    data = torch.tensor(
        signal,
        dtype=torch.float32
    ).reshape(-1, 10)

    model = load_model()

    with torch.no_grad():
        reconstructed = model(data)

    errors = torch.mean(
        (data - reconstructed) ** 2,
        dim=1
    )

    return errors


# Calculate threshold using normal signals
def calibrate_threshold(normal_signal):

    errors = calculate_errors(normal_signal)

    threshold = torch.quantile(
        errors,
        0.99
    ).item()

    return threshold


# Detect unusual signals
def detect_ml_anomalies(signal, threshold):

    errors = calculate_errors(signal)

    anomalies = []

    for group_index, error in enumerate(errors):

        if error.item() > threshold:

            anomalies.append({
                "start": group_index * 10,
                "end": group_index * 10 + 10,
                "error": error.item()
            })

    return anomalies


if __name__ == "__main__":

    from signal_simulator import (
        generate_rf_signal,
        generate_acoustic_signal
    )

    print("AETHERHOUND ML THRESHOLD CALIBRATION")
    print("------------------------------------")

    normal_rf = generate_rf_signal(
        samples=1000,
        include_anomalies=False
    )

    normal_acoustic = generate_acoustic_signal(
        samples=1000,
        include_anomalies=False
    )

    rf_threshold = calibrate_threshold(normal_rf)
    acoustic_threshold = calibrate_threshold(normal_acoustic)

    print("RF threshold:", rf_threshold)
    print("Acoustic threshold:", acoustic_threshold)

    print("------------------------------------")
    print("Threshold calibration completed!")
