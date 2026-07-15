from hypothesis import given, strategies as st
from unit_testing_assignment.src.q4_bank import BankAccount

# positive ints for operations
pos_ints = st.integers(min_value=1, max_value=1000)

@given(st.lists(pos_ints, min_size=1, max_size=30))
def test_bank_balance_never_negative_under_valid_deposits(deposits):
    acct = BankAccount("Alice", 0)
    for amt in deposits:
        acct.deposit(amt)
        assert acct.balance >= 0

@given(
    st.integers(min_value=0, max_value=5000),
    st.lists(pos_ints, min_size=1, max_size=40),
)
def test_bank_balance_never_negative_with_withdraw_attempts(start_balance, ops):
    acct = BankAccount("Alice", start_balance)
    for amt in ops:
        try:
            acct.withdraw(amt)
        except ValueError:
            pass
        assert acct.balance >= 0

@given(
    st.integers(min_value=0, max_value=5000),
    st.integers(min_value=0, max_value=5000),
    pos_ints,
)
def test_transfer_atomicity_property(a_start, b_start, amount):
    a = BankAccount("A", a_start)
    b = BankAccount("B", b_start)
    a0 = a.balance
    b0 = b.balance
    try:
        a.transfer_to(b, amount)
        # if succeed, amount must have been <= a0
        assert a.balance == a0 - amount
        assert b.balance == b0 + amount
    except ValueError:
        # failure should leave balances unchanged
        assert a.balance == a0
        assert b.balance == b0
