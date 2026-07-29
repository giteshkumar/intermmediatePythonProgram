"""
phone_formatter.py

Responsible for cleaning and formatting phone numbers
for Rave upload.

Business Rule:
- Phone number is optional.
- If available, it should contain numbers only.
- Remove:
    ()
    -
    spaces
    +
"""

import pandas as pd
import re



def format_phone(phone):
    """
    Convert phone number into numeric-only format.

    Examples:

    (555) 123-4567
        ->
    5551234567


    +1 555-123-4567
        ->
    15551234567
    """

    if phone is None:
        return None


    phone = str(phone).strip()


    if phone == "":
        return None


    # Keep only numbers

    phone = re.sub(
        r"\D",
        "",
        phone
    )


    return phone if phone else None




def normalize_phone_numbers(df: pd.DataFrame):
    """
    Normalize phone column in dataframe.

    Returns:
        Updated dataframe
    """

    phone_columns = [
        "Phone",
        "Phone Number",
        "phone",
        "phone_number"
    ]


    for column in phone_columns:

        if column in df.columns:

            df[column] = df[column].apply(
                format_phone
            )

            break


    return df
