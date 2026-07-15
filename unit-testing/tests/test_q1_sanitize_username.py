import pytest
from unit_testing_assignment.src.q1_sanitize import sanitize_username


def test_typical_cases():
    assert sanitize_username("Alice") == "alice"
    assert sanitize_username("bob_smith") == "bob_smith"


def test_spaces_to_underscore_and_lowercase():
    assert sanitize_username("Hello World") == "hello_world"
    assert sanitize_username("  Leading and  Trailing  ") == "leading_and_trailing"


def test_remove_punctuation():
    assert sanitize_username("john.doe!") == "johndoe"
    assert sanitize_username("user@name#") == "username"


def test_collapse_underscores_and_strip():
    assert sanitize_username("__foo__bar__") == "foo_bar"
    assert sanitize_username("a__b___c") == "a_b_c"


def test_empty_or_whitespace_only():
    assert sanitize_username("") == "user"
    assert sanitize_username("   ") == "user"


def test_unicode_and_emojis_removed():
    assert sanitize_username("héllo😊") == "hllo"  # accented and emoji stripped
    assert sanitize_username("用户123") == "123"  # non-ascii removed


def test_already_sanitized():
    s = "valid_name123"
    assert sanitize_username(s) == s


def test_leading_trailing_underscores():
    assert sanitize_username("_start") == "start"
    assert sanitize_username("end_") == "end"


def test_type_error_for_non_string():
    with pytest.raises(TypeError):
        sanitize_username(None)
    with pytest.raises(TypeError):
        sanitize_username(123)


@pytest.mark.parametrize("input_str,expected", [
    ("Multiple   Spaces", "multiple_spaces"),
    ("MixedCASE_and 123", "mixedcase_and_123"),
    ("___", "user"),
])
def test_parametrized_examples(input_str, expected):
    assert sanitize_username(input_str) == expected
