"""Lets `python -m niplayground` behave like the `niPlayground` command."""

import sys

from niplayground.cli import main

sys.exit(main())
