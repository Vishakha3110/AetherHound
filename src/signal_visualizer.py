
import matplotlib.pyplot as plt


def visualize_signals(rf_data, acoustic_data):

    # Create two graphs
    plt.figure(figsize=(12, 7))

    # RF Signal Graph
    plt.subplot(2, 1, 1)
    plt.plot(rf_data)
    plt.title("AetherHound - RF Signal Monitoring")
    plt.xlabel("Sample Number")
    plt.ylabel("Signal Strength")
    plt.grid(True)

    # Acoustic Signal Graph
    plt.subplot(2, 1, 2)
    plt.plot(acoustic_data)
    plt.title("AetherHound - Acoustic Signal Monitoring")
    plt.xlabel("Sample Number")
    plt.ylabel("Signal Strength")
    plt.grid(True)

    plt.tight_layout()

    # Display graphs
    plt.show()


if __name__ == "__main__":

    from signal_simulator import (
        generate_rf_signal,
        generate_acoustic_signal
    )

    rf_data = generate_rf_signal()
    acoustic_data = generate_acoustic_signal()

    visualize_signals(rf_data, acoustic_data)
