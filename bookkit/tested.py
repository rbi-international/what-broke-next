"""Record what a chapter was last run with.

Readers can then tell when it was tested and what to upgrade.
"""

import datetime
import platform
import sys
from importlib import metadata


def tested_with(packages=(), models=()):
    """Print this run's date, Python, system, and each package and model version."""
    today = datetime.date.today().isoformat()
    print(f"Run on      : {today}")
    print(f"Python      : {platform.python_version()} ({sys.implementation.name})")
    print(f"System      : {platform.system()} {platform.machine()}")
    for name in packages:
        try:
            version = metadata.version(name)
        except metadata.PackageNotFoundError:
            version = "not installed"
        print(f"{name:12s}: {version}")
    for name in models:
        print(f"model       : {name}")
