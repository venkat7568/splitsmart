"""Unit tests for DebtManager"""
import sys
sys.path.insert(0, '..')

from src.models import User, Group, Expense, Split
from src.services import DebtManager
import pytest


def test_debt_manager_creation():
    """Test creating a DebtManager"""
    dm = DebtManager()
    assert dm is not None


def test_update_debts_simple():
    """Test basic debt update"""
    # Setup
    alice = User("Alice", "alice@test.com")
    bob = User("Bob", "bob@test.com")
    carol = User("Carol", "carol@test.com")
    
    group = Group("Test Group")
    group.add_member(alice)
    group.add_member(bob)
    group.add_member(carol)
    
    # Bob pays 3000
    expense = Expense("Dinner", 3000, bob)
    expense.set_splits([
        Split(alice, 1000),
        Split(bob, 1000),
        Split(carol, 1000)
    ])
    
    dm = DebtManager()
    dm.update_debts(group, expense)
    
    debts = dm.get_debts(group)
    
    # Alice and Carol each owe Bob 1000
    assert len(debts) == 2
    
    total_owed_to_bob = sum(d.get_amount() for d in debts if d.get_to() == bob)
    assert total_owed_to_bob == 2000  # 1000 from Alice + 1000 from Carol


def test_debt_simplification():
    """Test debt simplification algorithm"""
    # Create users
    alice = User("Alice", "alice@test.com")
    bob = User("Bob", "bob@test.com")
    carol = User("Carol", "carol@test.com")
    
    group = Group("Test Group")
    group.add_member(alice)
    group.add_member(bob)
    group.add_member(carol)
    
    dm = DebtManager()
    
    # Expense 1: Bob pays 300 for all
    expense1 = Expense("Coffee", 300, bob)
    expense1.set_splits([
        Split(alice, 100),
        Split(bob, 100),
        Split(carol, 100)
    ])
    dm.update_debts(group, expense1)
    
    # Expense 2: Carol pays 300 for all
    expense2 = Expense("Snacks", 300, carol)
    expense2.set_splits([
        Split(alice, 100),
        Split(bob, 100),
        Split(carol, 100)
    ])
    dm.update_debts(group, expense2)
    
    debts = dm.get_debts(group)
    
    # After simplification:
    # Alice owes 200 total (100 to Bob, 100 to Carol)
    # Bob and Carol are even (Bob owes Carol 100, Carol owes Bob 100 = cancels)
    # Result should be simplified
    
    alice_debts = [d for d in debts if d.get_from() == alice]
    assert len(alice_debts) >= 1  # Alice owes someone
    
    total_alice_owes = sum(d.get_amount() for d in alice_debts)
    assert abs(total_alice_owes - 200) < 0.01  # Alice owes 200 total


def test_settlement():
    """Test recording a settlement"""
    from src.models import Transaction
    
    alice = User("Alice", "alice@test.com")
    bob = User("Bob", "bob@test.com")
    
    group = Group("Test Group")
    group.add_member(alice)
    group.add_member(bob)
    
    # Bob pays 1000
    expense = Expense("Dinner", 1000, bob)
    expense.set_splits([
        Split(alice, 500),
        Split(bob, 500)
    ])
    
    dm = DebtManager()
    dm.update_debts(group, expense)
    
    # Alice owes Bob 500
    debts_before = dm.get_debts(group)
    assert len(debts_before) == 1
    assert debts_before[0].get_amount() == 500
    
    # Alice pays Bob 500
    transaction = Transaction(alice, bob, 500)
    dm.record_settlement(group, transaction)
    
    # No more debts
    debts_after = dm.get_debts(group)
    assert len(debts_after) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])