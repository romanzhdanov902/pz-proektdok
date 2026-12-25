"""Классы предметной области (по диаграмме классов ЛР9)."""
from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class DocumentStatus(Enum):
    IN_WORK = "в работе"
    ON_CHECK = "на нормоконтроле"
    REWORK = "на доработке"
    APPROVED = "согласован"
    ISSUED = "выпущен"


@dataclass
class Customer:
    name: str
    inn: str
    address: str = ""


@dataclass
class Employee:
    full_name: str
    position: str
    hour_rate: float = 1500.0


@dataclass
class Timesheet:
    employee: Employee
    work_date: date
    hours: float
    comment: str = ""


@dataclass
class Remark:
    text: str
    closed: bool = False

    def close(self):
        self.closed = True


@dataclass
class Document:
    """Комплект документации по марке (АР, КР, ОВ ...)."""
    code: str
    title: str
    mark: str
    sheets: int = 1
    version: int = 1
    status: DocumentStatus = DocumentStatus.IN_WORK
    remarks: list = field(default_factory=list)

    def new_version(self):
        self.version += 1
        self.status = DocumentStatus.IN_WORK

    def open_remarks(self):
        return [r for r in self.remarks if not r.closed]


@dataclass
class Project:
    cipher: str
    object_name: str
    customer: Customer
    chief_engineer: Employee
    documents: list = field(default_factory=list)
    timesheets: list = field(default_factory=list)

    def add_document(self, doc: Document):
        self.documents.append(doc)

    def log_hours(self, sheet: Timesheet):
        if sheet.hours <= 0 or sheet.hours > 24:
            raise ValueError("часы должны быть в диапазоне (0; 24]")
        self.timesheets.append(sheet)

    def total_hours(self) -> float:
        return sum(t.hours for t in self.timesheets)

    def progress(self) -> float:
        if not self.documents:
            return 0.0
        done = sum(1 for d in self.documents if d.status == DocumentStatus.ISSUED)
        return round(done / len(self.documents) * 100, 1)
