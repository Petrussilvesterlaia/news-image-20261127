"""Copy the pre-rendered poster to the output directory.

The poster (entry.png) is the rendered deliverable that ships alongside
this script. This program only copies it into the grader's output
directory, so it runs with the Python standard library alone: no third
-party packages, no network access, no fonts, no image libraries.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)

    destination = os.path.join(output_dir, OUTPUT_NAME)
    shutil.copyfile(source, destination)

    print("copied {} -> {}".format(source, destination))
    return 0


if __name__ == "__main__":
    sys.exit(main())
