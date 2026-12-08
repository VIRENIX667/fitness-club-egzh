from abc import ABC, abstractmethod
from datetime import date, timedelta

class SubscriptionState(ABC):
    @abstractmethod
    def freeze(self, sub: "Subscription", days: int): pass
    @abstractmethod
    def can_book_workout(self) -> bool: pass
    @abstractmethod
    def can_enter_gym(self) -> bool: pass

class ActiveState(SubscriptionState):
    def freeze(self, sub: "Subscription", days: int):
        if days > sub.remaining_freeze_days:
            raise ValueError(f"Лимит асып кетті. Қолжетімді: {sub.remaining_freeze_days} күн.")
        sub.remaining_freeze_days -= days
        sub.end_date += timedelta(days=days)
        sub.state = FrozenState()
        print(f"[OK] Абонемент {days} күнге мұздатылды. Жаңа мерзімі: {sub.end_date}")

    def can_book_workout(self) -> bool: return True
    def can_enter_gym(self) -> bool: return True

class FrozenState(SubscriptionState):
    def freeze(self, sub: "Subscription", days: int):
        raise PermissionError("Абонемент қазірдің өзінде мұздатылған.")
    def can_book_workout(self) -> bool: return False
    def can_enter_gym(self) -> bool: return False

class ExpiredState(SubscriptionState):
    def freeze(self, sub: "Subscription", days: int):
        raise PermissionError("Мерзімі өткен абонементті мұздатуға болмайды.")
    def can_book_workout(self) -> bool: return False
    def can_enter_gym(self) -> bool: return False

class Subscription:
    def __init__(self, end_date: date, freeze_days: int):
        self.end_date = end_date
        self.remaining_freeze_days = freeze_days
        self.state: SubscriptionState = ActiveState()

    def freeze(self, days: int):
        self.state.freeze(self, days)

    def book_workout(self, workout_name: str):
        if not self.state.can_book_workout():
            print(f"[DENIED] '{workout_name}' сабағына жазылуға тыйым салынған (статус: Frozen/Expired).")
            return
        print(f"[SUCCESS] Сіз '{workout_name}' сабағына сәтті жазылдыңыз.")

if __name__ == "__main__":
    sub = Subscription(end_date=date(2027, 3, 8), freeze_days=14)
    sub.book_workout("Кешкі Йога")
    sub.freeze(7)
    sub.book_workout("CrossFit Intensive")
