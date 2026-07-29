"""
duplicate_handler.py

Handles duplicate homeowner records.

Business Rules:
1. Same email means same homeowner.
2. Same homeowner with multiple properties should have one Rave record.
3. Primary user should be retained over household members where possible.
"""

import pandas as pd


def remove_duplicates(df: pd.DataFrame):
    """
    Removes duplicate homeowner records.

    Returns:
        clean_dataframe
        duplicate_dataframe
    """

    if df.empty:
        return df, pd.DataFrame()


    duplicate_records = []


    # Work on a copy
    working_df = df.copy()


    #
    # Duplicate detection priority:
    #
    # 1. Email
    # 2. User ID
    #

    duplicate_mask = working_df.duplicated(
        subset=["Email"],
        keep="first"
    )


    duplicates = working_df[
        duplicate_mask
    ]


    duplicate_records.extend(
        duplicates.to_dict("records")
    )


    clean_df = working_df[
        ~duplicate_mask
    ]


    duplicate_df = pd.DataFrame(
        duplicate_records
    )


    clean_df = clean_df.reset_index(
        drop=True
    )

    duplicate_df = duplicate_df.reset_index(
        drop=True
    )


    return clean_df, duplicate_df
