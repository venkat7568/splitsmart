from src.models.group import Group
from src.models.user import User

def test_group_membership():
    g = Group("g1", "Trip", [User("1","A","a@x"), User("2","B","b@x")])
    assert len(g.members) == 2
