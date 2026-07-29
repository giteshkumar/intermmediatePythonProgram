"""
logger.py

Application logging configuration.

Creates:
    logs/process.log

Used by:
    main.py
"""

import logging
import os


LOG_FOLDER = "logs"

LOG_FILE = os.path.join(
    LOG_FOLDER,
    "process.log"
)


def get_logger():
    """
    Creates and returns application logger.
    """

    os.makedirs(
        LOG_FOLDER,
        exist_ok=True
    )


    logger = logging.getLogger(
        "RaveProcessor"
    )


    logger.setLevel(
        logging.INFO
    )


    # Avoid duplicate handlers
    if not logger.handlers:


        file_handler = logging.FileHandler(
            LOG_FILE
        )


        console_handler = logging.StreamHandler()


        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )


        file_handler.setFormatter(
            formatter
        )

        console_handler.setFormatter(
            formatter
        )


        logger.addHandler(
            file_handler
        )

        logger.addHandler(
            console_handler
        )


    return logger
