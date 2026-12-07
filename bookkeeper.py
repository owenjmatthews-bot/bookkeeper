#!/usr/bin/env python3
import sys
import os

# Add src to path so we can import bookkeeper module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cli import main

if __name__ == "__main__":
    main()
