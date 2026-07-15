import pytest
from unit_testing_assignment.src.q3_shipping import shipping_cost


def test_domestic_nonmember():
    assert shipping_cost(0, False, "domestic") == 5.00
    assert shipping_cost(10, False, "domestic") == 5.00 + 10 * 1.25


def test_international_nonmember():
    assert shipping_cost(0, False, "international") == 15.00
    assert shipping_cost(2, False, "international") == 15.00 + 2 * 3.50


def test_member_discount():
    # compute manually with 10% discount
    cost = shipping_cost(5, True, "domestic")
    expected = round((5.00 + 5 * 1.25) * 0.9, 2)
    assert cost == expected
    cost2 = shipping_cost(1, True, "international")
    expected2 = round((15.00 + 1 * 3.50) * 0.9, 2)
    assert cost2 == expected2


def test_rounding_behavior():
    # choose weight that produces more decimals
    # domestic: base5 + w*1.25 -> w=1.333 gives 6.666.. -> times 0.9 maybe
    cost = shipping_cost(1.333, False, "domestic")
    assert cost == round(5.00 + 1.333 * 1.25, 2)


def test_boundary_weights():
    assert shipping_cost(100, False, "domestic")
    assert shipping_cost(0, True, "international")


def test_invalid_weights():
    with pytest.raises(ValueError):
        shipping_cost(-1, False, "domestic")
    with pytest.raises(ValueError):
        shipping_cost(101, True, "international")
    with pytest.raises(ValueError):
        shipping_cost("heavy", False, "domestic")


def test_invalid_destination():
    with pytest.raises(ValueError):
        shipping_cost(10, False, "mars")


def test_membership_true_false():
    # check that non member and member differ for non-zero weight
    assert shipping_cost(10, False, "domestic") > shipping_cost(10, True, "domestic")
    # discount should apply even when weight is zero (members pay less)
    assert shipping_cost(0, False, "international") > shipping_cost(0, True, "international")
