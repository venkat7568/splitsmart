from decimal import Decimal
from src.models.user import User
from src.strategies.equal_split import EqualSplitStrategy

def test_equal_split_sums_to_amount():
    users = [User("1","A","a@x"), User("2","B","b@x"), User("3","C","c@x")]
    amount = Decimal("100.00")
    splits = EqualSplitStrategy().compute(users, amount)
    total = sum(s.amount for s in splits)
    assert total == amount
