#!/usr/bin/env python3
"""Compatibility entry to the single packaged Intenthera project-setup engine."""
import sys

if not sys.flags.isolated:
    sys.exit('Use python3 -I -B install.py with the reviewed complete kit.')

from pathlib import Path
import runpy

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parent / 'kit/scripts/project_setup.py'), run_name='__main__')
