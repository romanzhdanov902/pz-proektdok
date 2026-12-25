"""TDD: требование «рассчитать аванс по договору в процентах от суммы с НДС»."""
import pytest
from proektdok.domain import Customer, Employee, Project
from proektdok.pricing import ContractEstimate, FixedCost


@pytest.fixture
def estimate():
    p = Project("24-015", "Школа", Customer("ООО «СтройИнвест»", "1"), Employee("Иванов И.И.", "ГИП"))
    return ContractEstimate(p, FixedCost(100000))


def test_advance_30_percent_of_gross(estimate):
    assert estimate.advance(30) == 36000


@pytest.mark.parametrize("percent", [-1, 101])
def test_advance_outside_0_100_is_rejected(estimate, percent):
    with pytest.raises(ValueError):
        estimate.advance(percent)
