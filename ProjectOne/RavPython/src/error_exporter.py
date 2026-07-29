"""
error_exporter.py

Exports invalid records into an error report.

Output example:
    output/errors.csv

Purpose:
    - Records missing mandatory fields
    - Records invalid email formats
    - Helps client clean database issues
"""

import pandas as pd


def export_error_file(df: pd.DataFrame, output_file: str):
    """
    Export validation errors.

    Args:
        df:
            Error dataframe from validator.py

        output_file:
            CSV output path
    """

    if df.empty:

        # Create empty file with headers
        empty_df = pd.DataFrame(
            columns=[
                "Error Reason"
            ]
        )

        empty_df.to_csv(
            output_file,
            index=False
        )

        return output_file


    df.to_csv(
        output_file,
        index=False
    )


    return output_file
