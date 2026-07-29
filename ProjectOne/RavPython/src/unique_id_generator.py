"""
unique_id_generator.py

Creates stable unique IDs for Rave users.

Rules:
1. If WordPress User ID exists:
       Use it as Unique ID

2. If User ID does not exist:
       Generate UUID

3. Store generated UUID permanently
       in mapping/household_uuid.json

4. Same user gets the same ID every run
"""

import os
import json
import uuid

import pandas as pd


MAPPING_FILE = "mapping/household_uuid.json"



def load_mapping():
    """
    Load existing UUID mappings.
    """

    if not os.path.exists(MAPPING_FILE):
        return {}

    try:
        with open(
            MAPPING_FILE,
            "r"
        ) as file:

            return json.load(file)

    except Exception:
        return {}



def save_mapping(mapping):
    """
    Save UUID mappings.
    """

    os.makedirs(
        os.path.dirname(MAPPING_FILE),
        exist_ok=True
    )

    with open(
        MAPPING_FILE,
        "w"
    ) as file:

        json.dump(
            mapping,
            file,
            indent=4
        )



def create_household_key(row):
    """
    Creates a unique key for household member.

    Email is preferred.
    Otherwise use name combination.
    """

    email = row.get("Email")

    if email:
        return email.lower()


    first_name = row.get(
        "First Name",
        ""
    )

    last_name = row.get(
        "Last Name",
        ""
    )


    return (
        f"{first_name}_{last_name}"
    ).lower()



def assign_unique_ids(df: pd.DataFrame):
    """
    Assign unique IDs to dataframe.

    Returns:
        DataFrame with Unique ID column
    """

    mapping = load_mapping()


    unique_ids = []


    for _, row in df.iterrows():


        #
        # Existing WordPress User ID
        #

        user_id = None


        possible_columns = [
            "User ID",
            "user_id",
            "ID"
        ]


        for column in possible_columns:

            if column in df.columns:

                if row[column]:
                    user_id = row[column]
                    break



        if user_id:

            unique_id = str(user_id)


        else:

            #
            # Household member
            #

            key = create_household_key(
                row
            )


            if key in mapping:

                unique_id = mapping[key]

            else:

                unique_id = str(
                    uuid.uuid4()
                )

                mapping[key] = unique_id



        unique_ids.append(
            unique_id
        )


    df["Unique ID"] = unique_ids


    save_mapping(
        mapping
    )


    return df
