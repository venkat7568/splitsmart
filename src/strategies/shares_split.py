from .split_strategy import SplitStrategy
from ..models.split import Split
from typing import List, Dict, Any

class SharesSplitStrategy(SplitStrategy):
    """
    Each participant pays based on shares/ratios.
    
    Follows LSP: Can be substituted for SplitStrategy.
    """
    
    def calculate_splits(self, total_amount: float, participants: List, 
                        data: Dict[str, Any] = None) -> List:
        """
        Use shares/ratios for each participant.
        
        Example data: {"Alice": 1, "Bob": 2, "Carol": 3}
        Means Bob pays 2x Alice, Carol pays 3x Alice
        """
        if not data or not isinstance(data, dict):
            raise ValueError("Shares split requires data with user shares")
        
        # Calculate total shares
        total_shares = sum(data.values())
        if total_shares == 0:
            raise ValueError("Total shares cannot be zero")
        
        splits = []
        
        for user in participants:
            shares = data.get(user.get_name(), 0)
            if shares <= 0:
                raise ValueError(f"Invalid shares for {user.get_name()}")
            amount = round((shares / total_shares) * total_amount, 2)
            splits.append(Split(user, amount))
        
        # Adjust last split for rounding
        calculated_total = sum(split.get_amount() for split in splits)
        if not self.validate_total(total_amount, calculated_total):
            difference = round(total_amount - calculated_total, 2)
            last_split = splits[-1]
            adjusted_amount = last_split.get_amount() + difference
            splits[-1] = Split(last_split.get_user(), adjusted_amount)
        
        return splits