import pytest
from unit_testing_assignment.src.q2_parse_score import parse_score


def test_valid_scores():
    assert parse_score("42") == 42
    assert parse_score("  0  ") == 0
    assert parse_score("Score: 100") == 100
    assert parse_score("points=73;") == 73
    # digits embedded in text are still extracted
    assert parse_score("mix42text") == 42


def test_invalid_no_number():
    with pytest.raises(ValueError):
        parse_score("")
    with pytest.raises(ValueError):
        parse_score("no digits here")


def test_negative_and_too_large():
    with pytest.raises(ValueError):
        parse_score("-1")
    with pytest.raises(ValueError):
        parse_score("Score: -5")
    with pytest.raises(ValueError):
        parse_score("101")
    with pytest.raises(ValueError):
        parse_score("score=200")


def test_float_values_rejected():
    with pytest.raises(ValueError):
        parse_score("42.0")
    with pytest.raises(ValueError):
        parse_score("3.1415")
    # floats mixed with integers should also be rejected
    with pytest.raises(ValueError):
        parse_score("score=7.0 and 8")


def test_type_error_non_string():
    with pytest.raises(TypeError):
        parse_score(None)
    with pytest.raises(TypeError):
        parse_score(123)
