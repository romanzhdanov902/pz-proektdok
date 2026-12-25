"""Тесты фасада выпуска: внешняя рассылка заменена тест-дублёром (mock)."""
from unittest.mock import Mock
import pytest
from proektdok.domain import Customer, Employee, Project, Document, DocumentStatus, Remark
from proektdok.release import ReleaseFacade, Archive
from proektdok.rendering import DocumentSheet, Watermark, ApprovalStamp


@pytest.fixture
def project():
    p = Project("24-015", "Школа", Customer("ООО «СтройИнвест»", "7325000001"),
                Employee("Иванов И.И.", "ГИП"))
    p.add_document(Document("24-015-АР", "Архитектурные решения", "АР", sheets=12))
    return p


def test_issue_stores_document_and_notifies_customer(project):
    notifier = Mock()
    facade = ReleaseFacade(notifier=notifier)
    number = facade.issue(project, project.documents[0], "Сидоров П.П.")
    assert number == 1
    assert project.documents[0].status is DocumentStatus.ISSUED
    notifier.send.assert_called_once_with("ООО «СтройИнвест»", "24-015-АР: выпущен, инв. № 1")


def test_issue_with_open_remarks_returns_document_to_rework(project):
    doc = project.documents[0]
    doc.remarks.append(Remark("нет штампа"))
    notifier = Mock()
    assert ReleaseFacade(notifier=notifier).issue(project, doc, "Сидоров П.П.") == 0
    assert doc.status is DocumentStatus.REWORK
    notifier.send.assert_called_once()


def test_issue_foreign_document_raises(project):
    with pytest.raises(ValueError):
        ReleaseFacade(notifier=Mock()).issue(project, Document("X", "чужой", "ОВ"), "С.")


def test_archived_sheet_has_stamp_and_signature(project):
    archive = Archive()
    ReleaseFacade(archive=archive, notifier=Mock()).issue(project, project.documents[0], "Сидоров П.П.")
    text = archive.items[0]
    assert "[СОГЛАСОВАНО: н/контр. Сидоров П.П.]" in text
    assert "[Подписано ЭП: Иванов И.И.]" in text


def test_decorators_can_be_combined_in_any_order(project):
    base = DocumentSheet(project.documents[0], project)
    text = ApprovalStamp(Watermark(base, "НЕ ДЛЯ СТРОИТЕЛЬСТВА"), "С.").render()
    assert text.startswith("*** НЕ ДЛЯ СТРОИТЕЛЬСТВА ***")
    assert text.endswith("[СОГЛАСОВАНО: н/контр. С.]")


def test_progress_counts_issued_documents(project):
    project.add_document(Document("24-015-КР", "КР", "КР"))
    ReleaseFacade(notifier=Mock()).issue(project, project.documents[0], "С.")
    assert project.progress() == 50.0
