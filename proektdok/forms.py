"""Форма «Регистрация договора» (объект функционального тестирования, ЛР22)."""
from dataclasses import dataclass, field

AMOUNT_MIN, AMOUNT_MAX = 10_000, 50_000_000
ADVANCE_MIN, ADVANCE_MAX = 0, 100
APPROVAL_THRESHOLD = 50
PAYMENT_MODES = ("по этапам", "по завершении")


@dataclass
class FormResult:
    saved: bool
    errors: list = field(default_factory=list)
    status: str = ""
    stages: list = field(default_factory=list)


def _parse_int(raw):
    if raw is None or str(raw).strip() == "":
        return None, "обязательное поле"
    text = str(raw).strip()
    if not text.lstrip("-").isdigit():
        return None, "требуется целое число"
    return int(text), None


def submit_contract(amount, advance, payment_mode, expertise=False) -> FormResult:
    errors = []
    value, err = _parse_int(amount)
    if err:
        errors.append(f"Сумма: {err}")
    elif not AMOUNT_MIN <= value <= AMOUNT_MAX:
        errors.append(f"Сумма: допустимо от {AMOUNT_MIN} до {AMOUNT_MAX} руб.")
    adv, err = _parse_int(advance)
    if err:
        errors.append(f"Аванс: {err}")
    elif not ADVANCE_MIN <= adv <= ADVANCE_MAX:
        errors.append("Аванс: допустимо от 0 до 100 %")
    if payment_mode not in PAYMENT_MODES:
        errors.append("Порядок оплаты: выберите значение")
    if errors:
        return FormResult(False, errors)
    stages = ["П", "РД"]
    if expertise:
        stages.insert(1, "Экспертиза")
    status = "на согласовании у директора" if adv > APPROVAL_THRESHOLD else "действует"
    return FormResult(True, [], status, stages)
