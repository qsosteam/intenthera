#!/usr/bin/env python3
"""Compatibility entry to the single packaged Intenthera project-setup engine."""
from pathlib import Path
import runpy

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parent / 'kit/scripts/project_setup.py'), run_name='__main__')
