import uuid
from datetime import datetime
from typing import List

class Expense:
    """
    Represents an expense paid by one person.
    
    Follows DIP: Depends on SplitStrategy abstraction.
    Follows SRP: Only manages expense data, delegates split calculation.
    """
    
    def __init__(self, description: str, total_amount: float, paid_by):
        self.__id = str(uuid.uuid4())
        self.__description = description
        self.__total_amount = round(total_amount, 2)
        self.__paid_by = paid_by
        self.__splits = []
        self.__timestamp = datetime.now()
    
    def add_split(self, split) -> None:
        """Add a split to this expense"""
        self.__splits.append(split)
    
    def set_splits(self, splits: List) -> None:
        """Set all splits at once"""
        self.__splits = splits
    
    def get_id(self) -> str:
        return self.__id
    
    def get_description(self) -> str:
        return self.__description
    
    def get_total_amount(self) -> float:
        return self.__total_amount
    
    def get_paid_by(self):
        return self.__paid_by
    
    def get_splits(self) -> List:
        return self.__splits
    
    def get_timestamp(self) -> datetime:
        return self.__timestamp
    
    def __str__(self) -> str:
        return f"{self.__description}: ₹{self.__total_amount:.2f} (paid by {self.__paid_by.get_name()})"
    
    def __repr__(self) -> str:
        return f"Expense(id={self.__id}, desc={self.__description}, amount={self.__total_amount})"