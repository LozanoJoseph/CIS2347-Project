from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
standardized_folder = BASE_DIR / "data" / "standardized"

if standardized_folder.is_dir():
    print("Standardized folder exists. Skipping programs...")

else:
    print("Standardized folder does not exist. Running programs...")

    from additional_resources import convert_txt_csv
    convert_txt_csv.main()

    from additional_resources import standardize
    standardize.main()


from scripts import random_sampler
random_sampler.main()

from scripts import csv_to_pcap
csv_to_pcap.main()


