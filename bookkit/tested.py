"""Record what a chapter was last run with.

Readers can then tell when it was tested and what to upgrade.
"""

import datetime
import platform
import shutil
import subprocess
import sys
from importlib import metadata


def tested_with(packages=(), models=(), tools=()):
    """Print the run date, Python, system, and package, model and tool versions."""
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
    for name in tools:
        if shutil.which(name) is None:
            print(f"{name:12s}: not found")
            continue
        done = subprocess.run([name, "--version"], capture_output=True, text=True)
        out = done.stdout.strip()
        print(f"{name:12s}: {out.splitlines()[0] if out else 'unknown'}")
