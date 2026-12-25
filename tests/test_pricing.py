"""Модульные тесты стратегий расчёта стоимости (ЛР21). Схема: дано — действие — проверка."""
from datetime import date
import pytest
from proektdok.domain import Customer, Employee, Project, Document, Timesheet
from proektdok.pricing import HourlyCost, FixedCost, PerSheetCost, ContractEstimate


@pytest.fixture
def project():
    gip = Employee("Иванов И.И.", "ГИП", hour_rate=2000)
    eng = Employee("Петрова А.С.", "инженер", hour_rate=1500)
    p = Project("24-015", "Школа на 550 мест", Customer("ООО «СтройИнвест»", "7325000001"), gip)
    p.log_hours(Timesheet(gip, date(2026, 11, 2), 4))
    p.log_hours(Timesheet(eng, date(2026, 11, 2), 8))
    p.add_document(Document("24-015-АР", "Архитектурные решения", "АР", sheets=10))
    p.add_document(Document("24-015-КР", "Конструктивные решения", "КР", sheets=5))
    return p


def test_hourly_cost_sums_hours_times_rate(project):
    # дано: 4 ч × 2000 + 8 ч × 1500; действие: расчёт; проверка: 20 000
    assert ContractEstimate(project, HourlyCost()).net() == 20000


def test_hourly_cost_of_project_without_timesheets_is_zero(project):
    project.timesheets.clear()
    assert ContractEstimate(project, HourlyCost()).net() == 0


def test_fixed_cost_ignores_hours(project):
    assert ContractEstimate(project, FixedCost(350000)).net() == 350000


def test_fixed_cost_rejects_negative_amount():
    with pytest.raises(ValueError):
        FixedCost(-1)


def test_per_sheet_cost_uses_mark_rates_and_default(project):
    strategy = PerSheetCost({"АР": 5000})
    # 10 листов АР × 5000 + 5 листов КР × 4000 (ставка по умолчанию)
    assert ContractEstimate(project, strategy).net() == 70000


def test_urgent_surcharge_25_percent(project):
    assert ContractEstimate(project, FixedCost(100000), urgent=True).net() == 125000


def test_gross_includes_vat_20_percent(project):
    assert ContractEstimate(project, FixedCost(100000)).gross() == 120000


def test_strategy_can_be_replaced_at_runtime(project):
    est = ContractEstimate(project, HourlyCost())
    est.set_strategy(FixedCost(1))
    assert est.net() == 1


def test_log_hours_rejects_more_than_24(project):
    with pytest.raises(ValueError):
        project.log_hours(Timesheet(project.chief_engineer, date(2026, 11, 3), 25))


def test_project_progress_without_documents_is_zero(project):
    project.documents.clear()
    assert project.progress() == 0.0


def test_new_version_increments_and_returns_to_work(project):
    doc = project.documents[0]
    doc.new_version()
    assert (doc.version, doc.status.value) == (2, "в работе")


def test_closed_remark_is_not_open(project):
    from proektdok.domain import Remark
    doc = project.documents[0]
    doc.remarks.append(Remark("опечатка"))
    doc.remarks[0].close()
    assert doc.open_remarks() == []


def test_total_hours(project):
    assert project.total_hours() == 12


def test_zero_fixed_price_gives_zero_gross(project):
    assert ContractEstimate(project, FixedCost(0)).gross() == 0


def test_per_sheet_cost_for_large_project(project):
    project.documents.clear()
    for i in range(10_000):
        project.add_document(Document(f"Д-{i}", "лист", "ОВ", sheets=3))
    assert ContractEstimate(project, PerSheetCost()).net() == 10_000 * 3 * 4000
