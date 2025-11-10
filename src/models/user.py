import uuid

class User:
    """
    Represents a user in the system.
    
    Follows SRP: Only manages user data.
    Encapsulation: Private attributes with public getters.
    """
    
    def __init__(self, name: str, email: str):
        self.__id = str(uuid.uuid4())
        self.__name = name
        self.__email = email
    
    def get_id(self) -> str:
        return self.__id
    
    def get_name(self) -> str:
        return self.__name
    
    def get_email(self) -> str:
        return self.__email
    
    def __eq__(self, other) -> bool:
        """Check equality based on ID"""
        if not isinstance(other, User):
            return False
        return self.__id == other.__id
    
    def __hash__(self):
        """Make User hashable for use in sets/dicts"""
        return hash(self.__id)
    
    def __str__(self) -> str:
        return f"{self.__name} ({self.__email})"
    
    def __repr__(self) -> str:
        return f"User(id={self.__id}, name={self.__name})"