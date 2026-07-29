"""
Environment validation module.
"""

import platform
import sys


SUPPORTED_OS = [
    "Linux",
    "Windows",
    "Darwin"   # macOS identifier
]


def check_environment():

    current_os = platform.system()

    if current_os not in SUPPORTED_OS:
        raise EnvironmentError(
            f"Unsupported operating system: {current_os}"
        )


    python_version = sys.version_info


    if python_version.major != 3:
        raise EnvironmentError(
            "Python 3 is required"
        )


    return {
        "os": current_os,
        "python": platform.python_version()
    }
