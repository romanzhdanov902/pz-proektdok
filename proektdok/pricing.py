"""Паттерн Стратегия: способы расчёта стоимости проектных работ по договору."""
from abc import ABC, abstractmethod

VAT_RATE = 0.20          # НДС
URGENT_FACTOR = 1.25     # надбавка за срочность
ADVANCE_MIN, ADVANCE_MAX = 0, 100  # допустимый аванс, %


class CostStrategy(ABC):
    """Политика расчёта стоимости (Strategy)."""

    name = "базовая"

    @abstractmethod
    def base_cost(self, project) -> float:
        ...


class HourlyCost(CostStrategy):
    """Повременная оплата: фактические часы × ставка сотрудника."""

    name = "повременная"

    def base_cost(self, project) -> float:
        return sum(t.hours * t.employee.hour_rate for t in project.timesheets)


class FixedCost(CostStrategy):
    """Твёрдая цена договора."""

    name = "твёрдая цена"

    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError("цена не может быть отрицательной")
        self.amount = amount

    def base_cost(self, project) -> float:
        return self.amount


class PerSheetCost(CostStrategy):
    """Оплата за лист выпущенной документации (по маркам)."""

    name = "за лист"
    DEFAULT_RATE = 4000.0

    def __init__(self, rates: dict | None = None):
        self.rates = rates or {}

    def base_cost(self, project) -> float:
        total = 0.0
        for doc in project.documents:
            total += doc.sheets * self.rates.get(doc.mark, self.DEFAULT_RATE)
        return total


class ContractEstimate:
    """Контекст стратегии: смета по договору, стратегию можно сменить на лету."""

    def __init__(self, project, strategy: CostStrategy, urgent: bool = False):
        self.project = project
        self.strategy = strategy
        self.urgent = urgent

    def set_strategy(self, strategy: CostStrategy):
        self.strategy = strategy

    def net(self) -> float:
        cost = self.strategy.base_cost(self.project)
        if self.urgent:
            cost *= URGENT_FACTOR
        return round(cost, 2)

    def gross(self) -> float:
        return round(self.net() * (1 + VAT_RATE), 2)

    def advance(self, percent: float) -> float:
        """Сумма аванса: процент от стоимости с НДС."""
        if not ADVANCE_MIN <= percent <= ADVANCE_MAX:
            raise ValueError(f"процент аванса должен быть от {ADVANCE_MIN} до {ADVANCE_MAX}")
        return round(self.gross() * percent / 100, 2)
