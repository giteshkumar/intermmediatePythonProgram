"""
rave_exporter.py

Creates the final Rave upload CSV file.

Output:
    output/rave_people.csv

Required fields:
    First Name
    Last Name
    Unique ID
    Email
    Phone
"""


import pandas as pd



def export_rave_file(df: pd.DataFrame, output_file: str):
    """
    Export dataframe into Rave CSV format.

    Args:
        df:
            Processed homeowner dataframe

        output_file:
            Destination CSV path
    """


    if df.empty:
        raise ValueError(
            "No valid records available for Rave export"
        )


    # Possible column mappings
    column_mapping = {

        "First Name": [
            "First Name",
            "first_name",
            "firstname"
        ],

        "Last Name": [
            "Last Name",
            "last_name",
            "lastname"
        ],

        "Email": [
            "Email",
            "email",
            "Email Address"
        ],

        "Phone": [
            "Phone",
            "Phone Number",
            "phone"
        ],

        "Unique ID": [
            "Unique ID"
        ]
    }



    rave_df = pd.DataFrame()



    for target_column, possible_columns in column_mapping.items():

        found_column = None


        for column in possible_columns:

            if column in df.columns:
                found_column = column
                break


        if found_column:

            rave_df[target_column] = df[
                found_column
            ]

        else:

            # Optional fields
            if target_column == "Phone":

                rave_df[target_column] = ""

            else:

                rave_df[target_column] = ""



    # Ensure output order

    rave_df = rave_df[
        [
            "First Name",
            "Last Name",
            "Unique ID",
            "Email",
            "Phone"
        ]
    ]


    rave_df.to_csv(
        output_file,
        index=False
    )


    return output_file
