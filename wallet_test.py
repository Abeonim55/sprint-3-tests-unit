import pytest
from wallet import Wallet, InsufficientAmount

@pytest.fixture()
def empty_wallet():
    return Wallet()

@pytest.fixture()
def wallet():
    return Wallet(20)

def test_new_wallet_zero(empty_wallet):
    assert empty_wallet.balance == 0

def test_new_wallet_add_cash(wallet):
    wallet.add_cash(80)
    assert wallet.balance == 100

def test_wallet_withdraw_10(wallet):
    wallet.spend_cash(10)
    assert wallet.balance == 10

@pytest.mark.parametrize("earned,spent,expected", [(30, 10, 20), (20, 2, 18)])
def test_transactions(empty_wallet, earned, spent, expected):
    empty_wallet.add_cash(earned)
    empty_wallet.spend_cash(spent)
    assert empty_wallet.balance == expected

def test_wallet_insufficient_0_100(empty_wallet):
    with pytest.raises(InsufficientAmount):
        empty_wallet.spend_cash(100)

