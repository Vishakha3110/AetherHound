import csv
import os
from datetime import datetime


def log_anomalies(rf_anomalies, acoustic_anomalies):

    filename = "aetherhound_anomaly_log.csv"

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date",
                "Time",
                "Signal Type",
                "Position",
                "Signal Value"
            ])

        current_time = datetime.now()

        for position, value in rf_anomalies:
            writer.writerow([
                current_time.date(),
                current_time.time(),
                "RF",
                position,
                value
            ])

        for position, value in acoustic_anomalies:
            writer.writerow([
                current_time.date(),
                current_time.time(),
                "Acoustic",
                position,
                value
            ])

    print("\nAnomaly log saved successfully!")
    print("Log file:", filename)