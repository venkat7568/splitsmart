# 💰 SplitSmart - Expense Splitting Application

## ✨ Features

### Core Functionality

- ✅ **User Management** - Create and manage users
- ✅ **Group Creation** - Organize users into expense-sharing groups
- ✅ **Multiple Split Types**:
  - Equal split (divide equally)
  - Unequal split (custom amounts)
  - Percentage split (by percentages)
  - Shares split (by ratios like 1:2:3)
- ✅ **Automatic Debt Calculation** - Real-time debt tracking
- ✅ **Debt Simplification** - Minimizes number of transactions
- ✅ **Payment Recording** - Track settlements with audit trail
- ✅ **Transaction History** - Complete payment history

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- No external dependencies required!

### Installation

```bash
# 1. Clone or download the project
cd splitsmart

# 2. (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Run the application
python main.py
```

That's it! No pip install needed.

---

## 📁 Project Structure

```
splitsmart/
│
├── src/                          # Source code
│   ├── models/                   # Domain entities (Business objects)
│   │   ├── user.py              # User class - Encapsulation
│   │   ├── group.py             # Group class - Composition
│   │   ├── expense.py           # Expense class - DIP
│   │   ├── split.py             # Split class - Value object
│   │   ├── debt.py              # Debt class
│   │   └── transaction.py       # Transaction class
│   │
│   ├── strategies/              # Strategy Pattern - OCP
│   │   ├── split_strategy.py   # Abstract base (Abstraction)
│   │   ├── equal_split.py      # Equal split implementation
│   │   ├── unequal_split.py    # Unequal split implementation
│   │   ├── percentage_split.py # Percentage split implementation
│   │   └── shares_split.py     # Shares split implementation
│   │
│   ├── services/                # Business logic
│   │   └── debt_manager.py     # Debt calculation & simplification
│   │
│   └── app.py                   # CLI application - SRP
│
├── tests/                       # Unit tests
│   ├── test_user.py
│   ├── test_strategies.py
│   └── test_debt_manager.py
│
├── main.py                      # Entry point
├── README.md                    # This file
└── requirements.txt             # Dependencies (optional for testing)
```

---

## 📖 How to Use

### Step-by-Step Guide

#### 1️⃣ **Add Users**

```
Select: Option 1
Enter: Name and email for each user
Example: Alice, alice@example.com
```

#### 2️⃣ **Create Group**

```
Select: Option 2
Enter: Group name (e.g., "Goa Trip")
Select: Members by numbers (e.g., 1,2,3)
```

#### 3️⃣ **Add Expense**

```
Select: Option 3
Enter: Description (e.g., "Dinner")
Enter: Amount (e.g., 2400)
Select: Who paid
Choose: Split type (Equal/Unequal/Percentage/Shares)
```

#### 4️⃣ **View Debts**

```
Select: Option 4
See: Who owes whom and how much
```

#### 5️⃣ **Settle Up**

```
Select: Option 5
Choose: Debt to settle
Enter: Payment amount
```

---

## 🎯 Design Principles

### OOP Principles Demonstrated

#### 1. **Encapsulation**

```python
class User:
    def __init__(self, name, email):
        self.__id = uuid.uuid4()     # Private attribute
        self.__name = name            # Private attribute
  
    def get_name(self):              # Public getter
        return self.__name
```

**Where**: User, Group, Expense, all model classes
**Why**: Data protection, controlled access

---

#### 2. **Abstraction**

```python
class SplitStrategy(ABC):
    @abstractmethod
    def calculate_splits(self, total, participants, data):
        pass  # Interface defined, implementation hidden
```

**Where**: SplitStrategy abstract base class
**Why**: Hides complexity, defines contract

---

#### 3. **Inheritance**

```python
class EqualSplitStrategy(SplitStrategy):  # Inherits from base
    def calculate_splits(self, total, participants, data):
        # Specific implementation
```

**Where**: All strategy classes inherit from SplitStrategy
**Why**: Code reuse, "is-a" relationship

---

#### 4. **Polymorphism**

```python
# Same method call, different behavior
strategy = EqualSplitStrategy()      # or any other strategy
splits = strategy.calculate_splits(amount, users)
```

**Where**: Strategy pattern - all strategies interchangeable
**Why**: Flexibility, extensibility

---

### SOLID Principles Demonstrated

#### **S** - Single Responsibility Principle

**Each class has ONE job:**

- `User`: Manages user identity only
- `DebtManager`: Manages debts only (not in Group class)
- `EqualSplitStrategy`: Calculates equal splits only

**Example**: DebtManager is separate from Group

```python
# Good: Separated responsibilities
class Group:
    # Only manages members and expenses
  
class DebtManager:
    # Only manages debt calculations
```

---

#### **O** - Open/Closed Principle

**Open for extension, closed for modification:**

Adding a new split type requires ZERO changes to existing code:

```python
# Add new strategy (extension)
class CustomSplitStrategy(SplitStrategy):
    def calculate_splits(self, total, participants, data):
        # New logic here

# No modification needed to:
# - SplitStrategy class
# - Expense class
# - Any existing strategies
```

**Where**: Strategy pattern for split calculations
**Benefit**: Add features without breaking existing code

---

#### **L** - Liskov Substitution Principle

**Subclasses can replace parent class:**

```python
def process_expense(expense, strategy: SplitStrategy):
    splits = strategy.calculate_splits(...)
    # Works with ANY SplitStrategy implementation

# All work identically:
process_expense(expense, EqualSplitStrategy())
process_expense(expense, PercentageSplitStrategy())
process_expense(expense, CustomSplitStrategy())
```

**Where**: All strategy implementations
**Benefit**: True polymorphism

---

#### **I** - Interface Segregation Principle

**No fat interfaces:**

```python
class SplitStrategy(ABC):
    @abstractmethod
    def calculate_splits(self, ...):  # Only ONE focused method
        pass
    # No unnecessary methods forced on implementations
```

**Where**: SplitStrategy interface
**Benefit**: Clean, focused interfaces

---

#### **D** - Dependency Inversion Principle

**Depend on abstractions, not concrete classes:**

```python
class Expense:
    def set_splits(self, splits):
        self.__splits = splits
  
    # Expense does NOT know about:
    # - EqualSplitStrategy
    # - PercentageSplitStrategy
    # It only knows SplitStrategy (abstraction)
```

**Where**: Expense depends on SplitStrategy interface
**Benefit**: Loose coupling, flexibility

---

## 🏛️ Architecture

### Design Pattern: Strategy Pattern

```
┌─────────────────┐
│ SplitStrategy   │ ← Abstract Interface
│ (Abstract)      │
└────────┬────────┘
         │
    ┌────┴────┬────────┬──────────┐
    │         │        │          │
┌───▼───┐ ┌──▼───┐ ┌──▼────┐ ┌───▼────┐
│Equal  │ │Unequal│ │Percent│ │Shares  │
│Split  │ │Split  │ │Split  │ │Split   │
└───────┘ └───────┘ └───────┘ └────────┘
```

**Benefits**:

- Add new strategies without modifying existing code
- Each algorithm isolated and testable
- Client code works with any strategy

---

### Class Relationships

```
┌──────┐       ┌───────┐       ┌─────────┐
│ User │◄──────│ Group │◄──────│ Expense │
└──────┘   *   └───────┘   *   └─────────┘
                                     │
                                     │ uses
                                     ▼
                              ┌─────────────┐
                              │<<interface>>│
                              │SplitStrategy│
                              └──────┬──────┘
                                     △
                    ┌────────────────┼────────────────┐
                    │                │                │
              ┌─────▼─────┐   ┌─────▼──────┐   ┌────▼──────┐
              │EqualSplit │   │UnequalSplit│   │PercentSplit│
              └───────────┘   └────────────┘   └───────────┘
```

**Key Relationships**:

- Group **has-a** Users (composition)
- Group **has-a** Expenses (composition)
- Expense **uses** SplitStrategy (dependency)
- Strategies **implement** SplitStrategy (inheritance)

---

## 🧪 Testing

### Run Tests

```bash
# Install pytest (optional)
pip install pytest

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_strategies.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

### Test Coverage

- ✅ User creation and validation
- ✅ All split strategies (Equal, Unequal, Percentage, Shares)
- ✅ Debt calculation and simplification
- ✅ Settlement recording
- ✅ Group management

---

## 💡 Examples

### Example 1: Equal Split

```
Scenario: Dinner bill
- Total: ₹3000
- Participants: Alice, Bob, Carol
- Paid by: Bob

Result:
- Alice: ₹1000
- Bob: ₹1000
- Carol: ₹1000

Debts:
- Alice owes Bob ₹1000
- Carol owes Bob ₹1000
```

---

### Example 2: Percentage Split

```
Scenario: Hotel room
- Total: ₹6000
- Split: Alice 50%, Bob 30%, Carol 20%
- Paid by: Alice

Result:
- Alice: ₹3000 (50%)
- Bob: ₹1800 (30%)
- Carol: ₹1200 (20%)

Debts:
- Bob owes Alice ₹1800
- Carol owes Alice ₹1200
```

---

### Example 3: Debt Simplification

```
Before Simplification:
- Alice owes Bob ₹100
- Bob owes Carol ₹100

After Simplification:
- Alice owes Carol ₹100

(Reduced from 2 transactions to 1!)
```
