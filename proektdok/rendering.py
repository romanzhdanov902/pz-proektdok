"""Паттерн Декоратор: оформление выгружаемого листа документации."""
from abc import ABC, abstractmethod


class Sheet(ABC):
    """Компонент: то, что выводится на печать/в PDF."""

    @abstractmethod
    def render(self) -> str:
        ...


class DocumentSheet(Sheet):
    """Конкретный компонент: основная надпись комплекта."""

    def __init__(self, document, project):
        self.document = document
        self.project = project

    def render(self) -> str:
        d = self.document
        return (f"{self.project.cipher}-{d.mark} | {d.title} | изм. {d.version} | "
                f"листов: {d.sheets}")


class SheetDecorator(Sheet):
    """Базовый декоратор хранит ссылку на оборачиваемый лист."""

    def __init__(self, wrapped: Sheet):
        self.wrapped = wrapped

    def render(self) -> str:
        return self.wrapped.render()


class ApprovalStamp(SheetDecorator):
    """Штамп «Согласовано» с ФИО нормоконтролёра."""

    def __init__(self, wrapped: Sheet, inspector: str):
        super().__init__(wrapped)
        self.inspector = inspector

    def render(self) -> str:
        return f"{super().render()}\n[СОГЛАСОВАНО: н/контр. {self.inspector}]"


class Watermark(SheetDecorator):
    """Водяной знак, например «КОПИЯ» или «НЕ ДЛЯ СТРОИТЕЛЬСТВА»."""

    def __init__(self, wrapped: Sheet, text: str = "КОПИЯ"):
        super().__init__(wrapped)
        self.text = text

    def render(self) -> str:
        return f"*** {self.text} ***\n{super().render()}"


class DigitalSignature(SheetDecorator):
    """Отметка об электронной подписи ГИПа."""

    def __init__(self, wrapped: Sheet, signer: str):
        super().__init__(wrapped)
        self.signer = signer

    def render(self) -> str:
        return f"{super().render()}\n[Подписано ЭП: {self.signer}]"
