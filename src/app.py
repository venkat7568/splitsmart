"""
SplitSmartApp - Main CLI Application

SOLID: SRP - Only handles user interaction and coordination
Does NOT contain business logic (that's in other classes)
"""

from typing import List, Optional
from .models import User, Group, Expense, Transaction
from .strategies import (
    EqualSplitStrategy, UnequalSplitStrategy,
    PercentageSplitStrategy, SharesSplitStrategy
)
from .services import DebtManager


class SplitSmartApp:
    """
    Main application controller.
    
    Responsibilities:
    - Display menus
    - Get user input
    - Coordinate between classes
    - Display results
    
    Does NOT:
    - Calculate debts (DebtManager does that)
    - Calculate splits (Strategies do that)
    - Manage data (Models do that)
    """
    
    def __init__(self):
        self.__users: List[User] = []
        self.__groups: List[Group] = []
        self.__debt_manager = DebtManager()
        self.__current_group: Optional[Group] = None
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*60)
        print("         💰 SPLITSMART - Expense Splitting App")
        print("="*60 + "\n")
        
        while True:
            self.__print_menu()
            choice = input("\nEnter your choice (1-7): ").strip()
            
            print()  # Blank line for readability
            
            if choice == '1':
                self.__add_user()
            elif choice == '2':
                self.__create_group()
            elif choice == '3':
                self.__add_expense()
            elif choice == '4':
                self.__view_debts()
            elif choice == '5':
                self.__settle_up()
            elif choice == '6':
                self.__view_group_details()
            elif choice == '7':
                print("✓ Thank you for using SplitSmart! Goodbye!\n")
                break
            else:
                print("❌ Invalid choice. Please enter a number between 1-7.")
            
            input("\n[Press Enter to continue...]")
    
    def __print_menu(self):
        """Display main menu"""
        print("\n" + "─"*60)
        print("MAIN MENU:")
        print("─"*60)
        print("  1. Add User")
        print("  2. Create Group")
        print("  3. Add Expense")
        print("  4. View Debts")
        print("  5. Settle Up (Record Payment)")
        print("  6. View Group Details")
        print("  7. Exit")
        print("─"*60)
    
    def __add_user(self):
        """Add a new user to the system"""
        print("="*60)
        print("ADD NEW USER")
        print("="*60)
        
        name = input("\nEnter user name: ").strip()
        email = input("Enter email address: ").strip()
        
        try:
            user = User(name, email)
            self.__users.append(user)
            print(f"\n✓ SUCCESS: User '{name}' has been added!")
            print(f"  Email: {email}")
        except ValueError as e:
            print(f"\n❌ ERROR: {e}")
    
    def __create_group(self):
        """Create a new group and add members"""
        print("="*60)
        print("CREATE NEW GROUP")
        print("="*60)
        
        if not self.__users:
            print("\n❌ No users available. Please add users first (Option 1).")
            return
        
        group_name = input("\nEnter group name: ").strip()
        
        try:
            group = Group(group_name)
            
            # Display available users
            print("\n--- Available Users ---")
            for i, user in enumerate(self.__users, 1):
                print(f"  {i}. {user}")
            
            # Get member selection
            print("\nSelect members to add to the group")
            members_input = input("Enter numbers separated by commas (e.g., 1,2,3): ").strip()
            
            member_indices = [int(x.strip()) - 1 for x in members_input.split(',')]
            
            # Add members to group
            added_count = 0
            for idx in member_indices:
                if 0 <= idx < len(self.__users):
                    group.add_member(self.__users[idx])
                    added_count += 1
                else:
                    print(f"  Warning: Invalid member number {idx + 1}, skipping...")
            
            if added_count == 0:
                print("\n❌ No valid members added. Group not created.")
                return
            
            self.__groups.append(group)
            self.__current_group = group
            
            print(f"\n✓ SUCCESS: Group '{group_name}' created!")
            print(f"  Members: {added_count}")
            print(f"  Current group set to: {group_name}")
            
        except (ValueError, IndexError) as e:
            print(f"\n❌ ERROR: {e}")
    
    def __add_expense(self):
        """Add an expense to a group"""
        print("="*60)
        print("ADD EXPENSE")
        print("="*60)

        if not self.__groups:
            print("\n❌ No groups available. Please create a group first (Option 2).")
            return

        # Select group (if multiple groups exist)
        if len(self.__groups) > 1:
            print("\n--- Available Groups ---")
            for i, group in enumerate(self.__groups, 1):
                print(f"  {i}. {group}")

            try:
                group_idx = int(input("\nSelect group number: ").strip()) - 1
                group = self.__groups[group_idx]
            except (ValueError, IndexError):
                print("\n❌ Invalid group selection.")
                return
        else:
            group = self.__groups[0]

        self.__current_group = group
        print(f"\nUsing group: {group.get_name()}")

        members = group.get_members()

        if len(members) < 2:
            print("\n❌ Group needs at least 2 members to split expenses.")
            return

        try:
            # Get expense details
            print("\n--- Expense Details ---")
            description = input("Description (e.g., 'Dinner at restaurant'): ").strip()
            amount = float(input("Total amount (₹): ").strip())

            # Select who paid
            print("\n--- Who Paid? ---")
            for i, member in enumerate(members, 1):
                print(f"  {i}. {member.get_name()}")

            payer_idx = int(input("\nSelect payer number: ").strip()) - 1

            if payer_idx < 0 or payer_idx >= len(members):
                print("\n❌ Invalid payer selection.")
                return

            paid_by = members[payer_idx]

            # Create expense
            expense = Expense(description, amount, paid_by)

            # Select split type
            print("\n--- Split Type ---")
            print("  1. Equal (divide equally)")
            print("  2. Unequal (specific amounts for each person)")
            print("  3. Percentage (by percentages)")
            print("  4. Shares (by ratios like 1:2:3)")

            split_choice = input("\nSelect split type (1-4): ").strip()

            # Calculate splits based on chosen strategy
            splits = None
            strategy = None
            strategy_params = None  # store raw user inputs for traceability

            if split_choice == '1':
                # EQUAL SPLIT
                strategy = EqualSplitStrategy()
                splits = strategy.calculate_splits(amount, members)
                print("\n✓ Split equally among all members")

            elif split_choice == '2':
                # UNEQUAL SPLIT
                print("\n--- Enter Amount for Each Person ---")
                data = {}
                for member in members:
                    amt = float(input(f"  {member.get_name()}: ₹").strip())
                    data[member.get_name()] = amt
                strategy = UnequalSplitStrategy()
                splits = strategy.calculate_splits(amount, members, data)
                strategy_params = data
                print("\n✓ Unequal split applied")

            elif split_choice == '3':
                # PERCENTAGE SPLIT
                print("\n--- Enter Percentage for Each Person ---")
                print("(Must sum to 100)")
                data = {}
                for member in members:
                    pct = float(input(f"  {member.get_name()}: ").strip())
                    data[member.get_name()] = pct
                strategy = PercentageSplitStrategy()
                splits = strategy.calculate_splits(amount, members, data)
                strategy_params = data
                print("\n✓ Percentage split applied")

            elif split_choice == '4':
                # SHARES SPLIT
                print("\n--- Enter Shares for Each Person ---")
                print("(e.g., 1:2:3 means ratios)")
                data = {}
                for member in members:
                    shares = float(input(f"  {member.get_name()}: ").strip())
                    data[member.get_name()] = shares
                strategy = SharesSplitStrategy()
                splits = strategy.calculate_splits(amount, members, data)
                strategy_params = data
                print("\n✓ Shares split applied")

            else:
                print("\n❌ Invalid split type.")
                return

            # NEW: persist strategy on the expense (plus raw params)
            expense.set_strategy(strategy)

            # Set splits and add expense to group
            expense.set_splits(splits)
            group.add_expense(expense)

            # Update debts using DebtManager
            self.__debt_manager.update_debts(group, expense)

            # Display success
            print(f"\n✓ SUCCESS: Expense '{description}' recorded!")
            print(f"  Total: ₹{amount:.2f}")
            print(f"  Paid by: {paid_by.get_name()}")
            if expense.get_strategy_name():
                print(f"  Strategy: {expense.get_strategy_name()}")
            if expense.get_strategy_params():
                print(f"  Strategy params: {expense.get_strategy_params()}")

            print("\n--- Splits ---")
            for split in splits:
                print(f"  {split}")

        except (ValueError, IndexError) as e:
            print(f"\n❌ ERROR: {e}")

    
    def __view_debts(self):
        """View current debts in the group"""
        print("="*60)
        print("CURRENT DEBTS")
        print("="*60)
        
        if not self.__current_group:
            print("\n❌ No group selected.")
            print("   Please create a group or add an expense first.")
            return
        
        print(f"\nGroup: {self.__current_group.get_name()}")
        print("\n--- Outstanding Debts ---")
        
        debts = self.__debt_manager.get_debts(self.__current_group)
        
        if not debts:
            print("  ✓ No outstanding debts! Everyone is settled up. 🎉")
        else:
            for i, debt in enumerate(debts, 1):
                print(f"  {i}. {debt}")
            
            # Show total owed by each person
            print("\n--- Summary ---")
            owed_by = {}
            owed_to = {}
            
            for debt in debts:
                from_user = debt.get_from().get_name()
                to_user = debt.get_to().get_name()
                amount = debt.get_amount()
                
                owed_by[from_user] = owed_by.get(from_user, 0) + amount
                owed_to[to_user] = owed_to.get(to_user, 0) + amount
            
            if owed_by:
                print("  Owes money:")
                for user, amount in owed_by.items():
                    print(f"    {user}: ₹{amount:.2f}")
            
            if owed_to:
                print("  Should receive:")
                for user, amount in owed_to.items():
                    print(f"    {user}: ₹{amount:.2f}")
    
    def __settle_up(self):
        """Record a payment between users"""
        print("="*60)
        print("SETTLE UP - Record Payment")
        print("="*60)
        
        if not self.__current_group:
            print("\n❌ No group selected.")
            return
        
        debts = self.__debt_manager.get_debts(self.__current_group)
        
        if not debts:
            print("\n✓ No debts to settle! Everyone is already settled up.")
            return
        
        print("\n--- Current Debts ---")
        for i, debt in enumerate(debts, 1):
            print(f"  {i}. {debt}")
        
        try:
            # Select debt to settle
            debt_idx = int(input("\nSelect debt number to settle: ").strip()) - 1
            
            if debt_idx < 0 or debt_idx >= len(debts):
                print("\n❌ Invalid debt selection.")
                return
            
            debt = debts[debt_idx]
            max_amount = debt.get_amount()
            
            # Get payment amount
            print(f"\nMax amount: ₹{max_amount:.2f}")
            amount = float(input("Enter amount to pay: ₹").strip())
            
            if amount <= 0:
                print("\n❌ Amount must be positive.")
                return
            
            if amount > max_amount + 0.01:  # Small tolerance
                print(f"\n❌ Amount cannot exceed debt (₹{max_amount:.2f}).")
                return
            
            # Create and record transaction
            transaction = Transaction(debt.get_from(), debt.get_to(), amount)
            self.__debt_manager.record_settlement(self.__current_group, transaction)
            
            print(f"\n✓ SUCCESS: Payment recorded!")
            print(f"  {transaction}")
            
            if amount >= max_amount - 0.01:
                print(f"  Debt fully settled! ✓")
            else:
                remaining = max_amount - amount
                print(f"  Remaining debt: ₹{remaining:.2f}")
            
        except (ValueError, IndexError) as e:
            print(f"\n❌ ERROR: {e}")
    
    def __view_group_details(self):
        """View detailed information about current group"""
        print("="*60)
        print("GROUP DETAILS")
        print("="*60)
        
        if not self.__current_group:
            print("\n❌ No group selected.")
            return
        
        group = self.__current_group
        
        print(f"\nGroup Name: {group.get_name()}")
        
        # Display members
        members = group.get_members()
        print(f"\n--- Members ({len(members)}) ---")
        for i, member in enumerate(members, 1):
            print(f"  {i}. {member}")
        
        # Display expenses
        expenses = group.get_expenses()
        print(f"\n--- Expenses ({len(expenses)}) ---")
        
        if not expenses:
            print("  No expenses recorded yet.")
        else:
            total_spent = sum(e.get_total_amount() for e in expenses)
            
            for i, expense in enumerate(expenses, 1):
                print(f"  {i}. {expense}")
                print(f"     Date: {expense.get_timestamp().strftime('%Y-%m-%d %H:%M')}")
            
            print(f"\n  Total spent: ₹{total_spent:.2f}")
