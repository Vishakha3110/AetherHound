import csv
from datetime import datetime

def export_csv_report(rf_anomalies, acoustic_anomalies):

    filename = "aetherhound_report.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["AETHERHOUND ANOMALY REPORT"])
        writer.writerow(["Date and Time", datetime.now()])
        writer.writerow([])

        writer.writerow(["Signal Type", "Position", "Signal Value"])

        for position, value in rf_anomalies:
            writer.writerow(["RF", position, value])

        for position, value in acoustic_anomalies:
            writer.writerow(["Acoustic", position, value])

    print("\nCSV report saved successfully!")
    print("File name:", filename)