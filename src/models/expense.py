import uuid
from datetime import datetime
from typing import List, Optional, Any

class Expense:
    """
    Represents an expense paid by one person.
    SRP: holds data only. Splitting is done by strategy objects.
    """

    def __init__(self, description: str, total_amount: float, paid_by):
        self.__id = str(uuid.uuid4())
        self.__description = description
        self.__total_amount = round(float(total_amount), 2)
        self.__paid_by = paid_by
        self.__splits: List = []
        self.__timestamp = datetime.now()

        #storing the strategy object here
        self.__strategy: Optional[Any] = None

    # --- splits ---
    def add_split(self, split) -> None:
        self.__splits.append(split)

    def set_splits(self, splits: List) -> None:
        self.__splits = splits

    def get_splits(self) -> List:
        return self.__splits

    # --- strategy (minimal) ---
    def set_strategy(self, strategy: Any) -> None:
        self.__strategy = strategy

    def get_strategy(self) -> Optional[Any]:
        return self.__strategy

    def get_strategy_name(self) -> Optional[str]:
        if self.__strategy is None:
            return None
        # try to read a friendly name if the strategy exposes it
        return getattr(self.__strategy, "name", lambda: self.__strategy.__class__.__name__)()

    # --- metadata ---
    def get_id(self) -> str: return self.__id
    def get_description(self) -> str: return self.__description
    def get_total_amount(self) -> float: return self.__total_amount
    def get_paid_by(self): return self.__paid_by
    def get_timestamp(self) -> datetime: return self.__timestamp

    def __str__(self) -> str:
        s = self.get_strategy_name()
        s_part = f", strategy={s}" if s else ""
        return f"{self.__description}: ₹{self.__total_amount:.2f} (paid by {self.__paid_by.get_name()}{s_part})"

    def __repr__(self) -> str:
        return f"Expense(id={self.__id}, desc={self.__description}, amount={self.__total_amount}, strategy={self.get_strategy_name()})"
