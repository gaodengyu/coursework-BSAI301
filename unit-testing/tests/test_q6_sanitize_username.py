from hypothesis import given, strategies as st
from unit_testing_assignment.src.q1_sanitize import sanitize_username

ALLOWED = set("abcdefghijklmnopqrstuvwxyz0123456789_")

def is_allowed(s: str) -> bool:
    return all(ch in ALLOWED for ch in s)

@given(st.text())
def test_sanitize_only_allowed_characters(s):
    result = sanitize_username(s)
    assert result == "user" or is_allowed(result)

@given(st.text())
def test_sanitize_no_consecutive_underscores(s):
    result = sanitize_username(s)
    assert "__" not in result

@given(st.text())
def test_sanitize_no_leading_or_trailing_underscore(s):
    result = sanitize_username(s)
    assert not result.startswith("_")
    assert not result.endswith("_")

@given(st.text())
def test_sanitize_never_empty(s):
    result = sanitize_username(s)
    assert len(result) >= 1

@given(st.text())
def test_sanitize_idempotent(s):
    first = sanitize_username(s)
    second = sanitize_username(first)
    assert first == second
