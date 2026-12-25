"""Контрольный запрос после развёртывания: модуль импортируется и считает смету."""
from proektdok import __version__
from proektdok.domain import Customer, Employee, Project
from proektdok.pricing import ContractEstimate, FixedCost

p = Project("00-000", "smoke", Customer("smoke", "0"), Employee("smoke", "ГИП"))
assert ContractEstimate(p, FixedCost(1000)).gross() == 1200
print(f"proektdok {__version__}: OK")
