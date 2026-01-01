#!/usr/bin/env python3
"""
Entry point for the todo application when installed as a package.
"""
from .main import main as _main

def main():
    """Main entry point for the todo application."""
    _main()

if __name__ == "__main__":
    main()