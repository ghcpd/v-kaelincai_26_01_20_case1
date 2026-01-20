"""
Pytest configuration for the fixed issue_project tests.

This file provides common fixtures and configuration for all test files.
"""

import pytest


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "formatting: Tests related to formatting options"
    )
    config.addinivalue_line(
        "markers", "validation: Tests that validate correct API usage"
    )
