"""
------------------------------------------------------------
Project : Rave Data Processor
File    : main.py
Author  : Gitesh Kumar
Purpose : Main entry point for weekly CSV processing
------------------------------------------------------------
"""

import os
import sys

from src.csv_reader import load_csv
from src.data_cleaner import clean_dataframe
from src.validator import validate_dataframe
from src.duplicate_handler import remove_duplicates
from src.unique_id_generator import assign_unique_ids
from src.phone_formatter import normalize_phone_numbers
from src.rave_exporter import export_rave_file
from src.error_exporter import export_error_file
from src.duplicate_exporter import export_duplicate_file
from src.logger import get_logger
from src.environment import check_environment


environment = check_environment()

print(environment)


INPUT_FILE = "input/opt-details-data-2026-06-24.csv"

OUTPUT_FOLDER = "output"

RAVE_FILE = os.path.join(OUTPUT_FOLDER, "rave_people.csv")
ERROR_FILE = os.path.join(OUTPUT_FOLDER, "errors.csv")
DUPLICATE_FILE = os.path.join(OUTPUT_FOLDER, "duplicates.csv")


def create_output_directory():
    """
    Creates output folder if it does not exist.
    """
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def process():
    """
    Main application workflow.
    """

    logger = get_logger()

    logger.info("========================================")
    logger.info("Starting Weekly Rave Processing")
    logger.info("========================================")

    create_output_directory()

    try:

        ##################################################
        # STEP 1 : Read CSV
        ##################################################

        logger.info("Reading input CSV...")

        dataframe = load_csv(INPUT_FILE)

        logger.info(f"Rows Loaded : {len(dataframe)}")

        ##################################################
        # STEP 2 : Clean Data
        ##################################################

        logger.info("Cleaning Data...")

        dataframe = clean_dataframe(dataframe)

        ##################################################
        # STEP 3 : Validate Data
        ##################################################

        logger.info("Validating Data...")

        valid_df, error_df = validate_dataframe(dataframe)

        logger.info(f"Valid Records : {len(valid_df)}")
        logger.info(f"Error Records : {len(error_df)}")

        ##################################################
        # STEP 4 : Remove Duplicates
        ##################################################

        logger.info("Removing Duplicate Owners...")

        clean_df, duplicate_df = remove_duplicates(valid_df)

        logger.info(f"Duplicate Records : {len(duplicate_df)}")

        ##################################################
        # STEP 5 : Generate Unique IDs
        ##################################################

        logger.info("Assigning Unique IDs...")

        clean_df = assign_unique_ids(clean_df)

        ##################################################
        # STEP 6 : Format Phone Numbers
        ##################################################

        logger.info("Formatting Phone Numbers...")

        clean_df = normalize_phone_numbers(clean_df)

        ##################################################
        # STEP 7 : Export Files
        ##################################################

        logger.info("Writing Rave File...")

        export_rave_file(clean_df, RAVE_FILE)

        logger.info("Writing Duplicate Report...")

        export_duplicate_file(duplicate_df, DUPLICATE_FILE)

        logger.info("Writing Error Report...")

        export_error_file(error_df, ERROR_FILE)

        ##################################################
        logger.info("========================================")
        logger.info("Processing Completed Successfully")
        logger.info("========================================")

    except Exception as ex:

        logger.exception("Application Failed")

        print()
        print("Unexpected Error")
        print(str(ex))
        print()

        sys.exit(1)


if __name__ == "__main__":

    process()
