from .split_strategy import SplitStrategy
from ..models.split import Split
from typing import List, Dict, Any

class UnequalSplitStrategy(SplitStrategy):
    """
    Each participant pays a specific amount.
    
    Follows LSP: Can be substituted for SplitStrategy.
    """
    
    def calculate_splits(self, total_amount: float, participants: List, 
                        data: Dict[str, Any] = None) -> List:
        """
        Use specific amounts for each participant.
        
        Example data: {"Alice": 1000, "Bob": 1500, "Carol": 500}
        """
        if not data or not isinstance(data, dict):
            raise ValueError("Unequal split requires data with user amounts")
        
        splits = []
        calculated_total = 0
        
        for user in participants:
            amount = data.get(user.get_name(), 0)
            if amount <= 0:
                raise ValueError(f"Invalid amount for {user.get_name()}")
            splits.append(Split(user, amount))
            calculated_total += amount
        
        if not self.validate_total(total_amount, calculated_total):
            raise ValueError(
                f"Amounts don't sum to total. Total: ₹{total_amount}, "
                f"Sum: ₹{calculated_total}"
            )
        
        return splits