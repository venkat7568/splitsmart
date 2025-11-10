from .split_strategy import SplitStrategy
from ..models.split import Split
from typing import List, Dict, Any

class PercentageSplitStrategy(SplitStrategy):
    """
    Each participant pays a percentage of total.
    
    Follows LSP: Can be substituted for SplitStrategy.
    """
    
    def calculate_splits(self, total_amount: float, participants: List, 
                        data: Dict[str, Any] = None) -> List:
        """
        Use percentages for each participant.
        
        Example data: {"Alice": 40, "Bob": 40, "Carol": 20}
        """
        if not data or not isinstance(data, dict):
            raise ValueError("Percentage split requires data with user percentages")
        
        # Validate percentages sum to 100
        total_percentage = sum(data.values())
        if abs(total_percentage - 100) > 0.01:
            raise ValueError(f"Percentages must sum to 100. Got: {total_percentage}")
        
        splits = []
        
        for user in participants:
            percentage = data.get(user.get_name(), 0)
            if percentage <= 0:
                raise ValueError(f"Invalid percentage for {user.get_name()}")
            amount = round((percentage / 100) * total_amount, 2)
            splits.append(Split(user, amount))
        
        # Adjust last split for rounding
        calculated_total = sum(split.get_amount() for split in splits)
        if not self.validate_total(total_amount, calculated_total):
            difference = round(total_amount - calculated_total, 2)
            last_split = splits[-1]
            adjusted_amount = last_split.get_amount() + difference
            splits[-1] = Split(last_split.get_user(), adjusted_amount)
        
        return splits