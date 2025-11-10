import uuid
from typing import List

class Group:
    """
    Represents a group of users sharing expenses.
    
    Follows SRP: Only manages group membership and expenses.
    Composition: Group owns its members and expenses.
    """
    
    def __init__(self, name: str):
        self.__id = str(uuid.uuid4())
        self.__name = name
        self.__members = []
        self.__expenses = []
    
    def add_member(self, user) -> None:
        """Add a user to the group"""
        if user not in self.__members:
            self.__members.append(user)
    
    def add_expense(self, expense) -> None:
        """Add an expense to the group"""
        self.__expenses.append(expense)
    
    def get_id(self) -> str:
        return self.__id
    
    def get_name(self) -> str:
        return self.__name
    
    def get_members(self) -> List:
        return self.__members
    
    def get_expenses(self) -> List:
        return self.__expenses
    
    def get_member_by_name(self, name: str):
        """Find a member by name"""
        for member in self.__members:
            if member.get_name().lower() == name.lower():
                return member
        return None
    
    def __str__(self) -> str:
        return f"{self.__name} ({len(self.__members)} members, {len(self.__expenses)} expenses)"
    
    def __repr__(self) -> str:
        return f"Group(id={self.__id}, name={self.__name})"