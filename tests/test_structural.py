"""Pytest entry point for the project's offline structural checks.

The checks themselves live in ``tests/run_cases.py`` (also runnable through
``scripts/run_structural.py``); this wrapper exposes them to pytest so CI can
run them. The app refuses to start without a REVIEW_PASSWORD, so provide a
throwaway one for the test process when none is configured — the checks use
it only to sign in to the local review routes they exercise.
"""

import os
import sys
from pathlib import Path

os.environ.setdefault("REVIEW_PASSWORD", "test-only-password")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tests.run_cases import structural


def test_structural_checks_pass():
    assert structural()
