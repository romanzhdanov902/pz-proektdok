"""Характеризационные тесты: фиксируют поведение сметы до рефакторинга
и запускаются после каждого шага (ЛР19)."""
import importlib
import pytest

STEPS = ["step0_original", "step1_extract_method", "step2_constants",
         "step3_extract_class", "step4_polymorphism"]


def make(mod, ctype, urgent=False):
    c = mod.ContractCalc("ООО «СтройИнвест»", "7325000001", "Ульяновск", "ул. Гончарова, 1",
                         ctype, urgent)
    c.hours = [(10, 1500), (4, 2000)]
    c.sheets = [("АР", 12), ("КР", 8), ("ОВ", 5)]
    c.price = 300000
    return c


@pytest.fixture(params=STEPS)
def mod(request):
    return importlib.import_module(f"refactoring.{request.param}")


@pytest.mark.parametrize("ctype,urgent,net", [
    (1, False, 23000), (1, True, 28750),
    (2, False, 300000), (3, False, 116000), (3, True, 145000),
])
def test_net_total(mod, ctype, urgent, net):
    text = make(mod, ctype, urgent).print_estimate()
    assert f"Без НДС: {net}" in text


def test_header_and_vat(mod):
    text = make(mod, 2).print_estimate()
    assert text.startswith("СМЕТА\nЗаказчик: ООО «СтройИнвест» (ИНН 7325000001)\n")
    assert "Адрес: Ульяновск, ул. Гончарова, 1\n" in text
    assert "С НДС: 360000.0 руб." in text
