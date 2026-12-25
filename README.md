# ПроектДок — ИС проектной организации

![CI](https://github.com/romanzhdanov902/pz-proektdok/actions/workflows/ci.yml/badge.svg)

Учебный проект по дисциплине «Программная инженерия» (УлГУ, группа ПРИ-О-24\1, Жданов Р.С.).
Прототип модуля бизнес-логики информационной системы проектной организации:
учёт проектов, комплектов документации, трудозатрат, расчёт смет и выпуск документации.

## Что внутри
| Каталог | Содержание |
|---|---|
| `proektdok/` | исходный код (Python 3.10+) |
| `proektdok/pricing.py` | паттерн **Стратегия** — способы расчёта стоимости договора |
| `proektdok/rendering.py` | паттерн **Декоратор** — штамп, водяной знак, электронная подпись на листе |
| `proektdok/release.py` | паттерн **Фасад** — выпуск комплекта одним вызовом |
| `proektdok/forms.py` | форма «Регистрация договора» с валидацией |
| `refactoring/` | рефакторинг класса сметы по шагам (извлечение метода → полиморфизм) |
| `tests/` | 79 тестов pytest: модульные, характеризационные, функциональные; тест-дублёры, TDD |
| `ci/`, `.github/workflows/`, `.gitlab-ci.yml` | конвейер CI/CD: сборка, тесты с покрытием, flake8, radon, пакет, smoke-проверка |
| `docs/` | ТЗ, ER-модель, IDEF0, архитектура, UML-диаграммы |

## Запуск
```bash
pip install -r requirements.txt
python -m pytest --cov=proektdok --cov-branch   # 79 тестов, покрытие 100 %
./ci/run_pipeline.sh                            # локальный прогон всех этапов конвейера
```

## Пример
```python
from proektdok.pricing import ContractEstimate, HourlyCost, PerSheetCost

est = ContractEstimate(project, HourlyCost())
est.net()                                   # часы × ставки сотрудников
est.set_strategy(PerSheetCost({"АР": 5000}))
est.gross()                                 # за лист документации, с НДС 20 %
```

## Процесс
Разработка по модели GitHub Flow: каждая задача — отдельная ветка и pull request;
релизы помечаются тегами по семантическому версионированию (`v1.0`, `v1.1.0`).
