import pytest
from safety import validate_sql

def test_select_allowed():
    assert validate_sql("SELECT 1") == "SELECT 1"

def test_with_allowed():
    assert validate_sql("WITH t AS (SELECT 1 AS x) SELECT x FROM t")

def test_drop_blocked():
    with pytest.raises(ValueError):
        validate_sql("DROP TABLE orders")

def test_delete_blocked():
    with pytest.raises(ValueError):
        validate_sql("DELETE FROM orders")

def test_insert_blocked():
    with pytest.raises(ValueError):
        validate_sql("INSERT INTO orders VALUES (1)")

def test_update_blocked():
    with pytest.raises(ValueError):
        validate_sql("UPDATE orders SET o_totalprice = 0")

def test_multiple_statements_blocked():
    with pytest.raises(ValueError):
        validate_sql("SELECT 1; DELETE FROM orders")

def test_subquery_select_allowed():
    assert validate_sql("SELECT * FROM (SELECT 1 AS x) t")

def test_comment_does_not_hide_drop():
    with pytest.raises(ValueError):
        validate_sql("SELECT 1 -- hi\n; DROP TABLE orders")

def test_empty_blocked():
    with pytest.raises(ValueError):
        validate_sql("   ")