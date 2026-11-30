from pathlib import Path
import pandas as pd
import numpy as np

def main():

    BASE_DIR = Path(__file__).resolve().parent.parent

    INPUT_FILE = BASE_DIR / "data" / "original" / "normal_run_data" / "normal_run_data.txt"
    OUTPUT_DIR = BASE_DIR / "data" / "standardized"
    OUTPUT_FILE = OUTPUT_DIR / "normal_run_data.csv"

    # Create standardized directory if it doesn't exist
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = []

    with open(INPUT_FILE, "r") as f:
        for line_number, line in enumerate(f, start=1):
            part = line.split()

            if not part:
                continue

            try:
                timestamp = part[1]
                can_id = part[3]
                dlc = int(part[6])

                data = [np.nan] * 8

                for i, byte in enumerate(part[7:7 + dlc]):
                    if byte:
                        data[i] = byte.zfill(2)

                rows.append((timestamp, can_id, dlc, *data))

            except (IndexError, ValueError) as e:
                print(f"Skipping line {line_number}: {e}")

    columns = [
        "Timestamp", "CAN_ID", "DLC",
        "DATA0", "DATA1", "DATA2", "DATA3",
        "DATA4", "DATA5", "DATA6", "DATA7"
    ]

    df = pd.DataFrame(rows, columns=columns)

    df.to_csv(OUTPUT_FILE, index=False, na_rep="NaN")

    print("Conversion completed successfully.")
    print(f"Standardized file saved to: {OUTPUT_FILE}")
    print(df.head())
    
if __name__ == "__main__":
    main()