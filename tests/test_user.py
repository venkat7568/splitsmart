from src.models.user import User

def test_user_equality():
    assert User("1", "Alice", "alice@example.com") == User("1", "Alice", "alice@example.com")
