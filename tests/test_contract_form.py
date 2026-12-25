"""Функциональные тесты формы «Регистрация договора» (ЛР22).
Идентификатор тестового случая — технику тест-дизайна см. в отчёте."""
import pytest
from proektdok.forms import submit_contract

OK = dict(amount="500000", advance="30", payment_mode="по этапам", expertise=False)


def run(**over):
    data = {**OK, **over}
    return submit_contract(data["amount"], data["advance"], data["payment_mode"], data["expertise"])


CASES = [
    # id, изменения полей, ожидание: (saved, фрагмент ошибки или статус)
    ("TC-01", {}, (True, "действует")),
    ("TC-02", {"amount": "9999"}, (False, "Сумма: допустимо")),
    ("TC-03", {"amount": "10000"}, (True, "действует")),
    ("TC-04", {"amount": "10001"}, (True, "действует")),
    ("TC-05", {"amount": "50000000"}, (True, "действует")),
    ("TC-06", {"amount": "50000001"}, (False, "Сумма: допустимо")),
    ("TC-07", {"amount": ""}, (False, "Сумма: обязательное поле")),
    ("TC-08", {"amount": "сто тысяч"}, (False, "Сумма: требуется целое число")),
    ("TC-09", {"amount": "-500"}, (False, "Сумма: допустимо")),
    ("TC-10", {"amount": "12500.5"}, (False, "Сумма: требуется целое число")),
    ("TC-11", {"advance": "-1"}, (False, "Аванс: допустимо")),
    ("TC-12", {"advance": "0"}, (True, "действует")),
    ("TC-13", {"advance": "50"}, (True, "действует")),
    ("TC-14", {"advance": "51"}, (True, "на согласовании у директора")),
    ("TC-15", {"advance": "100"}, (True, "на согласовании у директора")),
    ("TC-16", {"advance": "101"}, (False, "Аванс: допустимо")),
    ("TC-17", {"advance": ""}, (False, "Аванс: обязательное поле")),
    ("TC-18", {"payment_mode": None}, (False, "Порядок оплаты")),
    ("TC-19", {"payment_mode": "по завершении"}, (True, "действует")),
    ("TC-20", {"expertise": True}, (True, "действует")),
    ("TC-21", {"advance": "80", "expertise": True}, (True, "на согласовании у директора")),
    ("TC-22", {"amount": "", "advance": "abc", "payment_mode": None}, (False, "Порядок оплаты")),
    ("TC-23", {"amount": "1 000 000"}, (False, "Сумма: требуется целое число")),
]


@pytest.mark.parametrize("cid,over,expected", CASES, ids=[c[0] for c in CASES])
def test_contract_form(cid, over, expected):
    res = run(**over)
    saved, marker = expected
    assert res.saved is saved
    if saved:
        assert res.status == marker
    else:
        assert any(marker in e for e in res.errors)


def test_TC20_expertise_adds_stage():
    assert run(expertise=True).stages == ["П", "Экспертиза", "РД"]


def test_TC22_all_errors_reported_at_once():
    assert len(run(amount="", advance="abc", payment_mode=None).errors) == 3
