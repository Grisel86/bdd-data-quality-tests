"""
business_steps.py - Step definitions for business rule validation.
"""

import pandas as pd
from behave import then


@then(
    'all values in column "{column}" should be greater than or equal to {value:d}'
)
def step_check_min_value(context, column, value):
    """Verify all non-null values meet a minimum threshold."""
    series = pd.to_numeric(context.df[column].dropna(), errors="coerce").dropna()
    violations = series[series < value]
    assert len(violations) == 0, (
        f"Column '{column}' has {len(violations)} values below {value}"
    )


@then('the column "{column}" should contain the value "{value}"')
def step_check_value_exists(context, column, value):
    """Verify that a specific value exists in a column."""
    values = context.df[column].unique().tolist()
    assert value in values, (
        f"Value '{value}' not found in column '{column}'"
    )


@then(
    'the total rows with "{column}" equal to "{value}" '
    "should be less than {threshold:d} percent"
)
def step_check_value_percentage(context, column, value, threshold):
    """Verify that rows matching a value are below a percentage threshold."""
    total = len(context.df)
    matches = len(context.df[context.df[column] == value])
    pct = (matches / total) * 100
    assert pct < threshold, (
        f"Rows with '{column}'='{value}' represent {pct:.1f}%, "
        f"threshold is {threshold}%"
    )


@then("there should be no orphan provinces without case data")
def step_check_no_orphans(context):
    """Verify every province has at least one row with case data."""
    provinces = context.df["provincia_nombre"].unique()
    for prov in provinces:
        subset = context.df[context.df["provincia_nombre"] == prov]
        cases = pd.to_numeric(
            subset["cantidad_casos"].dropna(), errors="coerce"
        ).dropna()
        assert len(cases) > 0, (
            f"Province '{prov}' has no valid case data"
        )
