-- База данных «ИС проектной организации» (SQLite)
-- Автор: Санкин Н.Ю., ПРИ-О-24\1

PRAGMA foreign_keys = ON;

-- Заказчик
CREATE TABLE customer (
    customer_id INTEGER PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    inn VARCHAR(12) NOT NULL UNIQUE,
    address VARCHAR(255),
    phone VARCHAR(20),
    email VARCHAR(100),
    contact_person VARCHAR(100)
);

-- Договор
CREATE TABLE contract (
    contract_id INTEGER PRIMARY KEY,
    number VARCHAR(30) NOT NULL UNIQUE,
    sign_date DATE,
    subject VARCHAR(255),
    amount DECIMAL(14,2),
    due_date DATE,
    status VARCHAR(20),
    customer_id INTEGER NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
);

-- Проект
CREATE TABLE project (
    project_id INTEGER PRIMARY KEY,
    code VARCHAR(20) NOT NULL UNIQUE,
    name VARCHAR(200) NOT NULL,
    object_type VARCHAR(50),
    start_date DATE,
    plan_end_date DATE,
    status VARCHAR(20),
    contract_id INTEGER NOT NULL,
    FOREIGN KEY (contract_id) REFERENCES contract(contract_id)
);

-- Стадия проекта
CREATE TABLE project_stage (
    stage_id INTEGER PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    start_date DATE,
    end_date DATE,
    status VARCHAR(20),
    project_id INTEGER NOT NULL,
    FOREIGN KEY (project_id) REFERENCES project(project_id)
);

-- Отдел
CREATE TABLE department (
    department_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20)
);

-- Должность
CREATE TABLE position (
    position_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    salary DECIMAL(10,2)
);

-- Сотрудник
CREATE TABLE employee (
    employee_id INTEGER PRIMARY KEY,
    last_name VARCHAR(50) NOT NULL,
    first_name VARCHAR(50) NOT NULL,
    middle_name VARCHAR(50),
    hire_date DATE,
    phone VARCHAR(20),
    email VARCHAR(100),
    department_id INTEGER NOT NULL,
    position_id INTEGER NOT NULL,
    FOREIGN KEY (department_id) REFERENCES department(department_id),
    FOREIGN KEY (position_id) REFERENCES position(position_id)
);

-- Участие в проекте
CREATE TABLE project_member (
    project_id INTEGER NOT NULL,
    employee_id INTEGER NOT NULL,
    role VARCHAR(50),
    join_date DATE,
    PRIMARY KEY (project_id, employee_id),
    FOREIGN KEY (project_id) REFERENCES project(project_id),
    FOREIGN KEY (employee_id) REFERENCES employee(employee_id)
);

-- Документ
CREATE TABLE document (
    document_id INTEGER PRIMARY KEY,
    mark VARCHAR(10),
    name VARCHAR(200) NOT NULL,
    version INTEGER,
    status VARCHAR(20),
    issue_date DATE,
    stage_id INTEGER NOT NULL,
    author_id INTEGER NOT NULL,
    FOREIGN KEY (stage_id) REFERENCES project_stage(stage_id),
    FOREIGN KEY (author_id) REFERENCES employee(employee_id)
);

-- Задание
CREATE TABLE task (
    task_id INTEGER PRIMARY KEY,
    description VARCHAR(255),
    plan_hours DECIMAL(6,1),
    due_date DATE,
    status VARCHAR(20),
    document_id INTEGER NOT NULL,
    employee_id INTEGER NOT NULL,
    FOREIGN KEY (document_id) REFERENCES document(document_id),
    FOREIGN KEY (employee_id) REFERENCES employee(employee_id)
);

-- Трудозатраты
CREATE TABLE timesheet (
    timesheet_id INTEGER PRIMARY KEY,
    work_date DATE,
    hours DECIMAL(4,1),
    comment VARCHAR(255),
    task_id INTEGER NOT NULL,
    employee_id INTEGER NOT NULL,
    FOREIGN KEY (task_id) REFERENCES task(task_id),
    FOREIGN KEY (employee_id) REFERENCES employee(employee_id)
);

-- Замечание
CREATE TABLE remark (
    remark_id INTEGER PRIMARY KEY,
    text VARCHAR(500),
    remark_date DATE,
    status VARCHAR(20),
    document_id INTEGER NOT NULL,
    author_id INTEGER NOT NULL,
    FOREIGN KEY (document_id) REFERENCES document(document_id),
    FOREIGN KEY (author_id) REFERENCES employee(employee_id)
);

-- Тестовые данные
INSERT INTO customer VALUES (1,'ООО «СтройИнвест»','7325123456','г. Ульяновск, ул. Гончарова, 10','+7 8422 41-00-01','info@stroyinvest.ru','Морозов П.С.');
INSERT INTO customer VALUES (2,'АО «Волгаэнерго»','7325654321','г. Ульяновск, ул. Минаева, 5','+7 8422 42-11-22','office@volgaenergo.ru','Лебедева О.В.');
INSERT INTO contract VALUES (1,'45/2026','2026-02-10','Разработка проектной и рабочей документации ЖК «Солнечный»',4800000,'2026-12-20','действует',1);
INSERT INTO contract VALUES (2,'51/2026','2026-03-02','Проект реконструкции подстанции ПС-12',2150000,'2026-10-30','действует',2);
INSERT INTO project VALUES (1,'2026-015','Жилой комплекс «Солнечный», корпус 1','жилое здание','2026-02-15','2026-12-15','в работе',1);
INSERT INTO project VALUES (2,'2026-021','Реконструкция подстанции ПС-12','энергетический объект','2026-03-10','2026-10-25','в работе',2);
INSERT INTO project_stage VALUES (1,'Проектная документация (П)','2026-02-15','2026-06-30','завершена',1);
INSERT INTO project_stage VALUES (2,'Рабочая документация (РД)','2026-07-01','2026-12-15','в работе',1);
INSERT INTO project_stage VALUES (3,'Рабочая документация (РД)','2026-03-10','2026-10-25','в работе',2);
INSERT INTO department VALUES (1,'Архитектурный отдел','+7 8422 41-20-01');
INSERT INTO department VALUES (2,'Конструкторский отдел','+7 8422 41-20-02');
INSERT INTO department VALUES (3,'Отдел инженерных систем','+7 8422 41-20-03');
INSERT INTO position VALUES (1,'Главный инженер проекта',120000);
INSERT INTO position VALUES (2,'Ведущий инженер',85000);
INSERT INTO position VALUES (3,'Инженер-проектировщик',65000);
INSERT INTO position VALUES (4,'Нормоконтролёр',70000);
INSERT INTO employee VALUES (101,'Кузнецов','Андрей','Викторович','2015-04-01','+7 917 100-00-01','kuznetsov@proekt.ru',1,1);
INSERT INTO employee VALUES (102,'Соколова','Мария','Игоревна','2019-09-16','+7 917 100-00-02','sokolova@proekt.ru',1,2);
INSERT INTO employee VALUES (103,'Павлов','Илья','Сергеевич','2021-02-01','+7 917 100-00-03','pavlov@proekt.ru',2,3);
INSERT INTO employee VALUES (104,'Орлова','Елена','Петровна','2018-06-11','+7 917 100-00-04','orlova@proekt.ru',3,4);
INSERT INTO project_member VALUES (1,101,'ГИП','2026-02-15');
INSERT INTO project_member VALUES (1,102,'Архитектор','2026-02-15');
INSERT INTO project_member VALUES (1,103,'Конструктор','2026-02-20');
INSERT INTO document VALUES (1,'АР','Архитектурные решения',2,'на проверке','2026-09-30',2,102);
INSERT INTO document VALUES (2,'КР','Конструктивные решения',1,'в разработке',NULL,2,103);
INSERT INTO task VALUES (1,'Разработать планы этажей 1-9',120,'2026-09-25','выполнено',1,102);
INSERT INTO task VALUES (2,'Расчёт монолитного каркаса',160,'2026-11-10','в работе',2,103);
INSERT INTO timesheet VALUES (1,'2026-09-21',8,'Планы 5-7 этажей',1,102);
INSERT INTO timesheet VALUES (2,'2026-10-05',7.5,'Расчёт плиты перекрытия',2,103);
INSERT INTO remark VALUES (1,'Не указаны отметки уровней на разрезе 1-1','2026-10-02','открыто',1,104);
