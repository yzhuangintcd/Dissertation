"""Loads the History class under test.

By default the tests run against the reference solution. To test another
file (a learner's spliced submission, or the empty template), set the
HISTORY_IMPL environment variable to its path:

    HISTORY_IMPL=topics/stacks/history.py pytest topics/stacks/tests
"""

import importlib.util
import os
from pathlib import Path

import pytest

TOPIC_DIR = Path(__file__).resolve().parent.parent


def load_history_class():
    impl_path = Path(os.environ.get("HISTORY_IMPL", TOPIC_DIR / "solution.py"))
    spec = importlib.util.spec_from_file_location("history_under_test", impl_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.History


@pytest.fixture
def history():
    """A fresh, empty History for each test."""
    return load_history_class()()
