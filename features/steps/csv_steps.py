"""
csv_steps.py - Step definitions for CSV data quality validation.
"""

import pandas as pd
from behave import given, then


@given('I load the CSV file "{filepath}"')
def step_load_csv(context, filepath):
    """Load a CSV file into a Pandas DataFrame."""
    try:
        context.df = pd.read_csv(filepath, encoding="utf-8")
    except UnicodeDecodeError:
        context.df = pd.read_csv(filepath, encoding="latin-1")
    assert context.df is not None, f"Failed to load {filepath}"
    assert len(context.df) > 0, f"File {filepath} is empty"


@then("the dataset should contain the following columns:")
def step_check_columns(context):
    """Verify that all expected columns exist in the dataset."""
    expected_columns = [row["column_name"] for row in context.table]
    actual_columns = context.df.columns.tolist()
    missing = set(expected_columns) - set(actual_columns)
    assert not missing, f"Missing columns: {missing}"


@then("the dataset should have more than {count:d} rows")
def step_check_row_count(context, count):
    """Verify minimum row count."""
    actual = len(context.df)
    assert actual > count, f"Expected more than {count} rows, got {actual}"


@then("the percentage of duplicated rows should be less than {threshold:d}")
def step_check_duplicates(context, threshold):
    """Verify duplicated rows are below threshold."""
    total = len(context.df)
    duplicated = context.df.duplicated().sum()
    pct = (duplicated / total) * 100
    assert pct < threshold, (
        f"Duplicate rate {pct:.1f}% exceeds threshold {threshold}%"
    )


@then('the column "{column}" should have no null values')
def step_check_no_nulls(context, column):
    """Verify a column has zero null values."""
    nulls = context.df[column].isnull().sum()
    assert nulls == 0, f"Column '{column}' has {nulls} null values"


@then('the column "{column}" should have less than {threshold:d} percent nulls')
def step_check_null_threshold(context, column, threshold):
    """Verify null percentage is within tolerance."""
    total = len(context.df)
    nulls = context.df[column].isnull().sum()
    pct = (nulls / total) * 100
    assert pct < threshold, (
        f"Column '{column}' has {pct:.1f}% nulls, threshold is {threshold}%"
    )


@then('the column "{column}" should be numeric')
def step_check_numeric(context, column):
    """Verify a column contains numeric data."""
    non_null = context.df[column].dropna()
    is_numeric = pd.to_numeric(non_null, errors="coerce").notna().all()
    assert is_numeric, f"Column '{column}' contains non-numeric values"


@then('the column "{column}" should have values between {min_val:d} and {max_val:d}')
def step_check_range(context, column, min_val, max_val):
    """Verify all values in a column fall within a range."""
    series = pd.to_numeric(context.df[column].dropna(), errors="coerce").dropna()
    out_of_range = series[(series < min_val) | (series > max_val)]
    assert len(out_of_range) == 0, (
        f"Column '{column}' has {len(out_of_range)} values "
        f"outside range [{min_val}, {max_val}]"
    )


@then('the column "{column}" should only contain:')
def step_check_allowed_values(context, column):
    """Verify a column only contains allowed values."""
    allowed = {row["value"] for row in context.table}
    actual = set(context.df[column].dropna().unique())
    invalid = actual - allowed
    assert not invalid, (
        f"Column '{column}' has unexpected values: {invalid}"
    )
