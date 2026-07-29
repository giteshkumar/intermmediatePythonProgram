"""
csv_reader.py

Responsible for loading CSV input files.
"""

import pandas as pd
import os


def load_csv(file_path):
    """
    Reads CSV file and returns pandas DataFrame.

    Args:
        file_path (str): CSV file location

    Returns:
        pandas.DataFrame
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Input file not found: {file_path}"
        )

    try:
        dataframe = pd.read_csv(file_path)

        return dataframe

    except Exception as error:
        raise Exception(
            f"Unable to read CSV file: {error}"
        )
