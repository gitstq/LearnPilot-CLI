"""
Entry point for LearnPilot CLI.

Allows running the application via: python -m learnpilot_cli
"""

import sys
from learnpilot_cli.cli import main


if __name__ == "__main__":
    sys.exit(main())
