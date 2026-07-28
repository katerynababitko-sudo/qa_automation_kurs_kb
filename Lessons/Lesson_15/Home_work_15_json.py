import json
import logging
from pathlib import Path

logging.basicConfig(
    filename="json_bid.log",
    level=logging.ERROR,
)


def validate_json_files(directory: str) -> None:
    for file_path in Path(directory).glob("*.json"):
        try:
            with open(file_path, encoding="utf-8") as file:
                json.load(file)

            print(f"{file_path.name} is correct json file.")

        except json.JSONDecodeError as e:
            print(f"{file_path.name} is not a valid JSON file.")
            logging.error(
                "Invalid JSON file : %s - %s",
                file_path.name,
                str(e)
            )

        except Exception as e:
            logging.error(
                "Failed to check file: %s - %s",
                file_path.name,
                str(e)
            )


validate_json_files("data_folder_json")

