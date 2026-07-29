"""
data_cleaner.py

Responsible for cleaning raw WordPress export data.
"""

import pandas as pd

from src.utilities import (
    clean_string,
    normalize_email,
    clean_name
)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans incoming homeowner data.

    Operations:
    - Remove unnecessary spaces
    - Normalize email
    - Standardize names
    - Remove completely empty rows

    Args:
        df: pandas DataFrame

    Returns:
        Cleaned DataFrame
    """

    if df.empty:
        return df


    # Clean all string columns
    for column in df.columns:

        df[column] = df[column].apply(
            clean_string
        )


    # Normalize email column
    email_columns = [
        "Email",
        "email",
        "Email Address"
    ]

    for column in email_columns:

        if column in df.columns:
            df[column] = df[column].apply(
                normalize_email
            )


    # Normalize first name
    first_name_columns = [
        "First Name",
        "first_name",
        "firstname"
    ]

    for column in first_name_columns:

        if column in df.columns:
            df[column] = df[column].apply(
                clean_name
            )


    # Normalize last name
    last_name_columns = [
        "Last Name",
        "last_name",
        "lastname"
    ]

    for column in last_name_columns:

        if column in df.columns:
            df[column] = df[column].apply(
                clean_name
            )


    # Remove completely blank rows
    df = df.dropna(
        how="all"
    )


    # Reset index
    df = df.reset_index(
        drop=True
    )


    return df
