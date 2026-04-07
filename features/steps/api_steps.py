"""
api_steps.py - Step definitions for REST API validation.
"""

import requests
from behave import given, then


@given('I send a GET request to "{url}"')
def step_send_get(context, url):
    """Send a GET request and store the response."""
    context.response = requests.get(url, timeout=10)
    context.response_data = context.response.json()


@then("the response status code should be {code:d}")
def step_check_status_code(context, code):
    """Verify the HTTP status code."""
    actual = context.response.status_code
    assert actual == code, f"Expected status {code}, got {actual}"


@then("the response should be a non-empty list")
def step_check_non_empty_list(context):
    """Verify the response is a list with at least one item."""
    data = context.response_data
    assert isinstance(data, list), f"Expected list, got {type(data)}"
    assert len(data) > 0, "Response list is empty"


@then("each item in the response should contain the fields:")
def step_check_fields_in_list(context):
    """Verify that each item in the response contains required fields."""
    required_fields = [row["field"] for row in context.table]
    data = context.response_data

    if not isinstance(data, list):
        data = [data]

    for i, item in enumerate(data):
        missing = [f for f in required_fields if f not in item]
        assert not missing, (
            f"Item {i} is missing fields: {missing}"
        )


@then('the field "{field}" should be of type "{expected_type}"')
def step_check_field_type(context, field, expected_type):
    """Verify a specific field has the expected Python type."""
    data = context.response_data

    if isinstance(data, list):
        data = data[0]

    value = data.get(field)
    assert value is not None, f"Field '{field}' not found in response"

    type_map = {"int": int, "str": str, "float": float, "bool": bool}
    expected = type_map.get(expected_type)
    assert expected is not None, f"Unknown type: {expected_type}"
    assert isinstance(value, expected), (
        f"Field '{field}' is {type(value).__name__}, expected {expected_type}"
    )
