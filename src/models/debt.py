# src/models/debt.py
class Debt:
    """Represents money owed from one user to another"""
    
    def __init__(self, from_user, to_user, amount: float):
        self.__from_user = from_user
        self.__to_user = to_user
        self.__amount = round(amount, 2)
    
    def get_from(self):
        return self.__from_user
    
    def get_to(self):
        return self.__to_user
    
    def get_amount(self) -> float:
        return self.__amount
    
    def set_amount(self, amount: float) -> None:
        self.__amount = round(amount, 2)
    
    def __str__(self) -> str:
        return f"{self.__from_user.get_name()} owes {self.__to_user.get_name()} ₹{self.__amount:.2f}"