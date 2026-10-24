import pytest
from safety import validate_sql

def test_select_allowed():
    assert validate_sql("SELECT 1") == "SELECT 1"

def test_drop_blocked():
    with pytest.raises(ValueError):
        validate_sql("DROP TABLE orders")

def test_multiple_statements_blocked():
    with pytest.raises(ValueError):
        validate_sql("SELECT 1; DELETE FROM orders")
