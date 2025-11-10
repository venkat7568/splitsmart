# src/models/transaction.py
import uuid
from datetime import datetime

class Transaction:
    """Records a payment between two users"""
    
    def __init__(self, from_user, to_user, amount: float):
        self.__id = str(uuid.uuid4())
        self.__from_user = from_user
        self.__to_user = to_user
        self.__amount = round(amount, 2)
        self.__timestamp = datetime.now()
    
    def get_from(self):
        return self.__from_user
    
    def get_to(self):
        return self.__to_user
    
    def get_amount(self) -> float:
        return self.__amount
    
    def get_timestamp(self) -> datetime:
        return self.__timestamp
    
    def __str__(self) -> str:
        return f"{self.__from_user.get_name()} paid {self.__to_user.get_name()} ₹{self.__amount:.2f}"