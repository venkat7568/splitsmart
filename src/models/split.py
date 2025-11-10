class Split:
    """
    Represents one person's share in an expense.
    Simple data class following SRP.
    """
    
    def __init__(self, user, amount: float):
        self.__user = user
        self.__amount = round(amount, 2)
    
    def get_user(self):
        return self.__user
    
    def get_amount(self) -> float:
        return self.__amount
    
    def __str__(self) -> str:
        return f"{self.__user.get_name()}: ₹{self.__amount:.2f}"
    
    def __repr__(self) -> str:
        return f"Split(user={self.__user.get_name()}, amount={self.__amount})"