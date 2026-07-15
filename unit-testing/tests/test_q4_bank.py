import pytest
from unit_testing_assignment.src.q4_bank import BankAccount


# Constructor validation

def test_construction_valid():
    acct = BankAccount("Alice", 0)
    assert acct.owner == "Alice"
    assert acct.balance == 0


def test_construction_invalid_owner():
    with pytest.raises(ValueError):
        BankAccount("   ", 10)
    with pytest.raises(ValueError):
        BankAccount(123, 0)


def test_construction_invalid_balance():
    with pytest.raises(ValueError):
        BankAccount("Bob", -1)
    with pytest.raises(ValueError):
        BankAccount("Bob", 5.5)


# Deposit tests

def test_deposit_valid():
    a = BankAccount("A", 0)
    a.deposit(10)
    assert a.balance == 10
    a.deposit(5)
    assert a.balance == 15


def test_deposit_invalid():
    a = BankAccount("A", 0)
    with pytest.raises(ValueError):
        a.deposit(0)
    with pytest.raises(ValueError):
        a.deposit(-5)
    with pytest.raises(ValueError):
        a.deposit(2.5)


# Withdraw tests

def test_withdraw_valid():
    a = BankAccount("A", 20)
    a.withdraw(5)
    assert a.balance == 15
    a.withdraw(15)
    assert a.balance == 0


def test_withdraw_invalid():
    a = BankAccount("A", 10)
    with pytest.raises(ValueError):
        a.withdraw(0)
    with pytest.raises(ValueError):
        a.withdraw(-1)
    with pytest.raises(ValueError):
        a.withdraw(11)
    with pytest.raises(ValueError):
        a.withdraw(2.5)


# Transfer tests

def test_transfer_success():
    a = BankAccount("A", 50)
    b = BankAccount("B", 20)
    a.transfer_to(b, 30)
    assert a.balance == 20
    assert b.balance == 50


def test_transfer_insufficient():
    a = BankAccount("A", 10)
    b = BankAccount("B", 5)
    a0 = a.balance
    b0 = b.balance
    with pytest.raises(ValueError):
        a.transfer_to(b, 20)
    assert a.balance == a0
    assert b.balance == b0


def test_transfer_invalid_amount():
    a = BankAccount("A", 10)
    b = BankAccount("B", 5)
    a0 = a.balance
    b0 = b.balance
    with pytest.raises(ValueError):
        a.transfer_to(b, 0)
    with pytest.raises(ValueError):
        a.transfer_to(b, -5)
    with pytest.raises(ValueError):
        a.transfer_to(b, 2.5)
    # balances unchanged after each failure
    assert a.balance == a0
    assert b.balance == b0


def test_transfer_invalid_target():
    a = BankAccount("A", 10)
    with pytest.raises(ValueError):
        a.transfer_to("not a bank", 5)
