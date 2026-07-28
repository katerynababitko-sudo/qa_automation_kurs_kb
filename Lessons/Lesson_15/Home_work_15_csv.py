import csv
from pathlib import Path


input_files = [
    "data_folder_csv/test_csv_1.csv",
    "data_folder_csv/test_csv_2.csv",
    "data_folder_csv/test_csv_3.csv",
]


def check_duplicates_in_csv(input_file):
    with open(input_file) as f:
        data = [tuple(row) for row in csv.reader(f)]

    if len(data) == len(set(data)):
        print(f"No duplicates found in {file}.")
    else:
        duplicate_count = len(data) - len(set(data))
        print(f"Found {duplicate_count} duplicate rows in {file}.")

        output_file = (
            f"{Path(input_file).stem}_uniq_data{Path(input_file).suffix}"
        )

        with open(output_file, "w") as f:
            writer = csv.writer(f)
            writer.writerows(set(data))
        print(f"Created file without duplicates for {file}: {output_file}")


for file in input_files:
    check_duplicates_in_csv(file)
