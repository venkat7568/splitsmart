"""
DebtManager - Debt Calculation & Simplification

SOLID Principles:
- SRP: Only manages debts (separated from Group)
- OCP: Can extend with new algorithms

Algorithm Explanation:
1. update_debts(): Creates debts from expense splits
2. simplify_debts(): Minimizes transactions using net balance algorithm
"""

from typing import List, Dict
from ..models.debt import Debt
from ..models.transaction import Transaction


class DebtManager:
    """
    Manages all debt calculations and simplifications.
    
    Why separate from Group?
    - SRP: Debt logic is complex enough for its own class
    - Testability: Can test independently
    - Reusability: Could manage debts across multiple groups
    """
    
    def __init__(self):
        # Store debts per group: {group_id: [Debt1, Debt2, ...]}
        self.__group_debts: Dict[str, List[Debt]] = {}
        
        # Store all transactions for audit trail
        self.__transactions: List[Transaction] = []
    
    def update_debts(self, group, expense) -> None:
        """
        Update debts after an expense is added.
        
        Logic:
        - Person who paid should GET BACK money from others
        - Each person who didn't pay owes the payer their share
        
        Example:
            Bob paid ₹2400
            Alice's share: ₹800
            Bob's share: ₹800
            Carol's share: ₹800
            
            Result:
            - Alice owes Bob ₹800
            - Carol owes Bob ₹800
            - Bob owes Bob ₹0 (himself, skip)
        
        Args:
            group: Group object
            expense: Expense object with splits
        """
        group_id = group.get_id()
        
        # Initialize debt list for this group if not exists
        if group_id not in self.__group_debts:
            self.__group_debts[group_id] = []
        
        paid_by = expense.get_paid_by()
        
        # For each split, create/update debt
        for split in expense.get_splits():
            split_user = split.get_user()
            amount = split.get_amount()
            
            # Skip if person paid for their own share
            if split_user == paid_by:
                continue
            
            # This person owes the payer
            self.__add_or_update_debt(group_id, split_user, paid_by, amount)
        
        # Simplify debts after each update
        self.simplify_debts(group)
    
    def __add_or_update_debt(self, group_id: str, from_user, to_user, amount: float) -> None:
        """
        Add new debt or update existing debt between two users.
        
        Args:
            group_id: Group identifier
            from_user: User who owes money
            to_user: User who should receive money
            amount: Amount to add to debt
        """
        debts = self.__group_debts[group_id]
        
        # Check if debt already exists between these users
        for debt in debts:
            if debt.get_from() == from_user and debt.get_to() == to_user:
                # Update existing debt
                debt.set_amount(debt.get_amount() + amount)
                return
        
        # Create new debt
        debts.append(Debt(from_user, to_user, amount))
    
    def simplify_debts(self, group) -> None:
        """
        Simplify debts by calculating net balances.
        
        Algorithm:
        1. Calculate net balance for each user
           - Positive balance = should receive money (creditor)
           - Negative balance = should pay money (debtor)
        2. Match debtors to creditors to minimize transactions
        
        Example:
            Before:
            - Alice owes Bob ₹100
            - Bob owes Carol ₹100
            
            After simplification:
            - Alice owes Carol ₹100
            (One transaction instead of two!)
        
        Args:
            group: Group object
        """
        group_id = group.get_id()
        
        if group_id not in self.__group_debts:
            return
        
        # Step 1: Calculate net balance for each user
        balances = {}
        
        for debt in self.__group_debts[group_id]:
            from_user = debt.get_from()
            to_user = debt.get_to()
            amount = debt.get_amount()
            
            # from_user owes money (negative balance)
            balances[from_user] = balances.get(from_user, 0) - amount
            
            # to_user should receive money (positive balance)
            balances[to_user] = balances.get(to_user, 0) + amount
        
        # Step 2: Separate creditors and debtors
        creditors = []  # Users who should receive money
        debtors = []    # Users who should pay money
        
        for user, balance in balances.items():
            if balance > 0.01:  # Creditor (tolerance for rounding)
                creditors.append([user, balance])
            elif balance < -0.01:  # Debtor
                debtors.append([user, -balance])  # Store as positive
        
        # Step 3: Match debtors to creditors (Greedy algorithm)
        simplified = []
        
        i, j = 0, 0
        while i < len(debtors) and j < len(creditors):
            debtor, debt_amount = debtors[i]
            creditor, credit_amount = creditors[j]
            
            # Take minimum of what debtor owes and creditor needs
            amount = min(debt_amount, credit_amount)
            
            # Create simplified debt
            simplified.append(Debt(debtor, creditor, amount))
            
            # Update remaining amounts
            debtors[i][1] -= amount
            creditors[j][1] -= amount
            
            # Move to next debtor/creditor if fully settled
            if debtors[i][1] < 0.01:
                i += 1
            if creditors[j][1] < 0.01:
                j += 1
        
        # Replace old debts with simplified debts
        self.__group_debts[group_id] = simplified
    
    def get_debts(self, group) -> List[Debt]:
        """
        Get all current debts for a group.
        
        Args:
            group: Group object
        
        Returns:
            List of Debt objects (copy to prevent external modification)
        """
        group_id = group.get_id()
        return self.__group_debts.get(group_id, []).copy()
    
    def record_settlement(self, group, transaction: Transaction) -> None:
        """
        Record a payment and update debts accordingly.
        
        When someone pays someone back:
        1. Record transaction for audit trail
        2. Reduce/remove the debt
        
        Args:
            group: Group object
            transaction: Transaction object recording the payment
        """
        # Add to transaction history
        self.__transactions.append(transaction)
        
        group_id = group.get_id()
        
        if group_id not in self.__group_debts:
            return
        
        from_user = transaction.get_from()
        to_user = transaction.get_to()
        amount = transaction.get_amount()
        
        # Find and reduce the debt
        debts = self.__group_debts[group_id]
        
        for debt in debts:
            if debt.get_from() == from_user and debt.get_to() == to_user:
                new_amount = debt.get_amount() - amount
                
                if new_amount <= 0.01:  # Debt fully paid (with tolerance)
                    debts.remove(debt)
                else:  # Partial payment
                    debt.set_amount(new_amount)
                
                break
    
    def get_transactions(self) -> List[Transaction]:
        """
        Get all transactions (audit trail).
        
        Returns:
            List of all Transaction objects
        """
        return self.__transactions.copy()