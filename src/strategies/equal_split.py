from .split_strategy import SplitStrategy
from ..models.split import Split
from typing import List, Dict, Any

class EqualSplitStrategy(SplitStrategy):
    """
    Divides expense equally among all participants.
    
    Follows LSP: Can be substituted for SplitStrategy.
    """
    
    def calculate_splits(self, total_amount: float, participants: List, 
                        data: Dict[str, Any] = None) -> List:
        """
        Divide amount equally among participants.
        
        Example: ₹3000 / 3 people = ₹1000 each
        """
        if not participants:
            raise ValueError("No participants provided")
        
        per_person = round(total_amount / len(participants), 2)
        splits = []
        
        for user in participants:
            splits.append(Split(user, per_person))
        
        # Adjust last split for rounding differences
        calculated_total = sum(split.get_amount() for split in splits)
        if not self.validate_total(total_amount, calculated_total):
            difference = round(total_amount - calculated_total, 2)
            last_split = splits[-1]
            adjusted_amount = last_split.get_amount() + difference
            splits[-1] = Split(last_split.get_user(), adjusted_amount)
        
        return splits