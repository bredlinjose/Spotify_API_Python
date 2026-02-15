import json
from datetime import datetime

import yaml
import os

class Common_Utils:
    @staticmethod
    def load_data(file_path):
        """
        Load data from a JSON or YAML file.
        :param file_path: Path to the data file.
        :return: Parsed data as a Python dict or list.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Data file not found: {file_path}")

        _, ext = os.path.splitext(file_path)

        with open(file_path, 'r', encoding='utf-8') as file:
            if ext.lower() in ['.yaml', '.yml']:
                return yaml.safe_load(file)
            elif ext.lower() == '.json':
                return json.load(file)
            else:
                raise ValueError("Unsupported file type: Only JSON and YAML supported.")

    @staticmethod
    def update_json_by_path(file_path, json_path, new_value):
        """
        Update the value of a key in a nested JSON file using a dot-separated path.

        :param file_path: Path to the JSON file
        :param json_path: Dot-separated path (e.g., 'track_id.1.manasilaayo')
        :param new_value: The new value to set
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        # Load JSON
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        keys = json_path.split('.')
        d = data

        for i, key in enumerate(keys[:-1]):
            if key.isdigit():
                key = int(key)
            d = d[key]

        final_key = keys[-1]
        if final_key.isdigit():
            final_key = int(final_key)

        d[final_key] = new_value

        # Write back to the file
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)

        print(f"Updated '{json_path}' to '{new_value}' in {file_path}")

    @staticmethod
    def generate_timestamp(format="%d-%b_%H-%M-%S"):
        return datetime.now().strftime(format)
