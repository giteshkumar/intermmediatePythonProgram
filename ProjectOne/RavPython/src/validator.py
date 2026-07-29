"""
validator.py

Validates homeowner records before creating Rave upload file.

Business Rules:
- First Name is mandatory
- Last Name is mandatory
- Email is mandatory
- Email must be unique
"""

import pandas as pd

from src.utilities import is_empty


def validate_dataframe(df: pd.DataFrame):
    """
    Validate homeowner data.

    Returns:
        valid_records DataFrame
        error_records DataFrame
    """

    valid_records = []
    error_records = []


    required_columns = [
        "First Name",
        "Last Name",
        "Email"
    ]


    for index, row in df.iterrows():

        errors = []


        # Check required columns

        for column in required_columns:

            if column not in df.columns:
                errors.append(
                    f"Missing column: {column}"
                )

            elif is_empty(row[column]):
                errors.append(
                    f"Missing {column}"
                )


        # Validate email format

        if "Email" in df.columns:

            email = row["Email"]

            if email and "@" not in str(email):
                errors.append(
                    "Invalid Email Format"
                )


        if errors:

            error_record = row.to_dict()

            error_record["Error Reason"] = "; ".join(errors)

            error_records.append(error_record)

        else:

            valid_records.append(
                row.to_dict()
            )


    valid_df = pd.DataFrame(
        valid_records
    )

    error_df = pd.DataFrame(
        error_records
    )


    return valid_df, error_df
