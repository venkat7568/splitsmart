from abc import ABC, abstractmethod
from typing import List, Dict, Any

class SplitStrategy(ABC):
    """
    Abstract base class for split strategies.
    
    Follows OCP: Open for extension (new strategies), closed for modification.
    Follows DIP: Provides abstraction that high-level code depends on.
    """
    
    @abstractmethod
    def calculate_splits(self, total_amount: float, participants: List, 
                        data: Dict[str, Any] = None) -> List:
        """
        Calculate splits for an expense.
        
        Args:
            total_amount: Total expense amount
            participants: List of User objects
            data: Additional data needed for calculation (amounts, percentages, etc.)
        
        Returns:
            List of Split objects
        """
        pass
    
    def validate_total(self, total_amount: float, calculated_total: float) -> bool:
        """Validate that splits sum to total (with small tolerance for rounding)"""
        return abs(total_amount - calculated_total) < 0.01