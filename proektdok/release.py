"""Паттерн Фасад: выпуск комплекта документации одним вызовом."""
from .domain import DocumentStatus
from .rendering import DocumentSheet, ApprovalStamp, DigitalSignature


class NormControl:
    """Подсистема нормоконтроля."""

    def check(self, document) -> bool:
        return not document.open_remarks() and document.sheets > 0


class Archive:
    """Подсистема архива выпущенной документации."""

    def __init__(self):
        self.items = []

    def store(self, text: str) -> int:
        self.items.append(text)
        return len(self.items)


class Notifier:
    """Подсистема уведомлений (в рабочей системе — e-mail)."""

    def send(self, to: str, message: str) -> None:  # pragma: no cover - внешняя система
        raise NotImplementedError("отправка почты недоступна в прототипе")


class ReleaseFacade:
    """Фасад: скрывает порядок работы нормоконтроля, оформления, архива и рассылки."""

    def __init__(self, norm_control=None, archive=None, notifier=None):
        self.norm_control = norm_control or NormControl()
        self.archive = archive or Archive()
        self.notifier = notifier or Notifier()

    def issue(self, project, document, inspector: str) -> int:
        if document not in project.documents:
            raise ValueError("документ не относится к проекту")
        if not self.norm_control.check(document):
            document.status = DocumentStatus.REWORK
            self.notifier.send(project.chief_engineer.full_name,
                               f"{document.code}: возвращён на доработку")
            return 0
        sheet = DigitalSignature(ApprovalStamp(DocumentSheet(document, project), inspector),
                                 project.chief_engineer.full_name)
        number = self.archive.store(sheet.render())
        document.status = DocumentStatus.ISSUED
        self.notifier.send(project.customer.name,
                           f"{document.code}: выпущен, инв. № {number}")
        return number
