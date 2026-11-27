#!/usr/bin/env python3
"""Copy the generated entry image to the output directory.

The entry image (entry.png) lives next to this script. This program copies
it byte-for-byte to /output/entry.png, creating the output directory when
needed. The copy is fully deterministic: the same input always produces
the same output bytes.
"""

import os
import shutil
import sys


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")

    if not os.path.isfile(source):
        print("Error: source image not found: {}".format(source),
              file=sys.stderr)
        sys.exit(1)

    output_dir = "/output"
    destination = os.path.join(output_dir, "entry.png")

    os.makedirs(output_dir, exist_ok=True)

    with open(source, "rb") as src:
        data = src.read()

    with open(destination, "wb") as dst:
        dst.write(data)

    print("Wrote {} ({} bytes)".format(destination, len(data)))


if __name__ == "__main__":
    main()
