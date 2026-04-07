"""
environment.py - Behave hooks for setup and teardown.
"""


def before_all(context):
    """Runs before the entire test suite."""
    context.config.setup_logging()
    print("\n Starting BDD Data Quality Tests...\n")


def after_all(context):
    """Runs after the entire test suite."""
    print("\n BDD Data Quality Tests completed.\n")
