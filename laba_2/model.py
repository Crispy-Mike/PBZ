from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
from sqlalchemy import create_engine
from datetime import date, timedelta
from pathlib import Path

Base = declarative_base()


class Warehouse(Base):
    __tablename__ = 'warehouses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    number = Column(String(20), nullable=False)
    name = Column(String(100), nullable=False)
    phone = Column(String(20))

    inventories = relationship('Inventory', back_populates='warehouse', cascade='all, delete-orphan')
    invoices = relationship('Invoice', back_populates='warehouse', cascade='all, delete-orphan')


class Inventory(Base):
    __tablename__ = 'inventories'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    type = Column(String(50), nullable=False)   # спецодежда, инструменты и т.п.
    quantity = Column(Integer, nullable=False, default=0)
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'), nullable=False)

    warehouse = relationship('Warehouse', back_populates='inventories')


class Invoice(Base):
    __tablename__ = 'invoices'

    id = Column(Integer, primary_key=True, autoincrement=True)
    date = Column(Date, nullable=False, default=date.today)
    type = Column(String(10), nullable=False)          # 'приход' или 'расход'
    employee_name = Column(String(100), nullable=False)
    employee_position = Column(String(100))
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'), nullable=False)

    warehouse = relationship('Warehouse', back_populates='invoices')
    items = relationship('InvoiceItem', back_populates='invoice', cascade='all, delete-orphan')


class InvoiceItem(Base):
    __tablename__ = 'invoice_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    invoice_id = Column(Integer, ForeignKey('invoices.id'), nullable=False)
    name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)

    invoice = relationship('Invoice', back_populates='items')


# ----------------------------------------------------------------------
# Подключение к БД и сессия
# ----------------------------------------------------------------------
# Путь к БД абсолютный: файл всегда создаётся рядом с model.py,
# независимо от рабочей директории запуска (PyCharm, консоль и т.д.)
DB_PATH = str(Path(__file__).parent / "laba2.db")
engine = create_engine(f"sqlite:///{DB_PATH}", echo=False)
SessionLocal = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_session():
    return SessionLocal()


def ensure_demo_data():
    s = SessionLocal()
    if s.query(Warehouse).count() > 0:
        s.close()
        return

    w1 = add_warehouse(s, "1", "Центральный склад", "+7 (495) 123-45-67")
    w2 = add_warehouse(s, "2", "Вспомогательный склад", "+7 (495) 765-43-21")
    w3 = add_warehouse(s, "3", "Склад производственного цеха", "+7 (495) 555-55-55")

    add_inventory(s, "Куртка рабочая", "спецодежда", 0, w1.id)
    add_inventory(s, "Каска защитная", "спецодежда", 0, w1.id)
    add_inventory(s, "Молоток", "инструменты", 0, w1.id)
    add_inventory(s, "Отвертка", "инструменты", 0, w1.id)
    add_inventory(s, "Ящик для инструментов", "подсобные средства", 0, w1.id)
    add_inventory(s, "Перчатки", "спецодежда", 0, w2.id)
    add_inventory(s, "Лопата", "инструменты", 0, w2.id)
    add_inventory(s, "Стеллаж", "подсобные средства", 0, w2.id)
    add_inventory(s, "Халат", "спецодежда", 0, w3.id)
    add_inventory(s, "Дрель", "инструменты", 0, w3.id)

    add_invoice(s, date.today() - timedelta(days=30), "приход",
                "Иванов Иван Иванович", "кладовщик", w1.id,
                [("Куртка рабочая", 50), ("Каска защитная", 30), ("Молоток", 15)])
    add_invoice(s, date.today() - timedelta(days=25), "приход",
                "Петров Пётр Петрович", "кладовщик", w1.id,
                [("Отвертка", 40), ("Ящик для инструментов", 10)])
    add_invoice(s, date.today() - timedelta(days=20), "приход",
                "Сидорова Анна Сергеевна", "кладовщик", w2.id,
                [("Перчатки", 80), ("Лопата", 25)])
    add_invoice(s, date.today() - timedelta(days=15), "приход",
                "Иванов Иван Иванович", "заведующий складом", w2.id,
                [("Стеллаж", 8)])
    add_invoice(s, date.today() - timedelta(days=10), "приход",
                "Кузнецова Мария Алексеевна", "кладовщик", w3.id,
                [("Халат", 60), ("Дрель", 5)])

    # Расходные накладные
    add_invoice(s, date.today() - timedelta(days=5), "расход",
                "Николаев Николай Николаевич", "бригадир", w1.id,
                [("Молоток", 5), ("Куртка рабочая", 10)])
    add_invoice(s, date.today() - timedelta(days=2), "расход",
                "Иванов Иван Иванович", "кладовщик", w2.id,
                [("Перчатки", 20), ("Лопата", 5)])

    s.close()


def all_warehouses(s):
    return s.query(Warehouse).all()


def add_warehouse(s, number, name, phone):
    w = Warehouse(number=number, name=name, phone=phone or None)
    s.add(w)
    s.commit()
    return w


def update_warehouse(s, wid, number, name, phone):
    w = s.query(Warehouse).get(wid)
    if w:
        w.number, w.name, w.phone = number, name, phone or None
        s.commit()
    return w


def delete_warehouse(s, wid):
    w = s.query(Warehouse).get(wid)
    if w:
        s.delete(w)
        s.commit()


# --- Инвентарь ---
def all_inventories(s):
    return s.query(Inventory).all()


def add_inventory(s, name, type_, quantity, warehouse_id):
    i = Inventory(name=name, type=type_, quantity=quantity, warehouse_id=warehouse_id)
    s.add(i)
    s.commit()
    return i


def update_inventory(s, iid, name, type_, quantity, warehouse_id):
    i = s.query(Inventory).get(iid)
    if i:
        i.name, i.type, i.quantity, i.warehouse_id = name, type_, quantity, warehouse_id
        s.commit()
    return i


def delete_inventory(s, iid):
    i = s.query(Inventory).get(iid)
    if i:
        s.delete(i)
        s.commit()


# --- Накладные ---
def all_invoices(s):
    return s.query(Invoice).all()


def add_invoice(s, date_, type_, employee_name, employee_position, warehouse_id, items):
    inv = Invoice(date=date_, type=type_, employee_name=employee_name,
                  employee_position=employee_position or None, warehouse_id=warehouse_id)
    for name, qty in items:
        inv.items.append(InvoiceItem(name=name, quantity=qty))
    s.add(inv)
    # Обновляем остаток на складе
    for name, qty in items:
        delta = qty if type_ == 'приход' else -qty
        _adjust(s, warehouse_id, name, delta)
    s.commit()
    return inv


def update_invoice(s, iid, date_, type_, employee_name, employee_position, warehouse_id, items):
    inv = s.query(Invoice).get(iid)
    if inv:
        inv.date, inv.type = date_, type_
        inv.employee_name = employee_name
        inv.employee_position = employee_position or None
        inv.warehouse_id = warehouse_id
        inv.items.clear()
        for name, qty in items:
            inv.items.append(InvoiceItem(name=name, quantity=qty))
        s.commit()
    return inv


def delete_invoice(s, iid):
    inv = s.query(Invoice).get(iid)
    if inv:
        s.delete(inv)
        s.commit()


def _adjust(s, warehouse_id, name, delta):
    i = s.query(Inventory).filter_by(warehouse_id=warehouse_id, name=name).first()
    if i:
        i.quantity = max(i.quantity + delta, 0)
    else:
        s.add(Inventory(name=name, type='не указан', quantity=max(delta, 0),
                        warehouse_id=warehouse_id))


# ----------------------------------------------------------------------
# Запросы из задания
# ----------------------------------------------------------------------

def inv_by_type_and_warehouse(s, type_, warehouse_id):
    q = s.query(Inventory).filter_by(warehouse_id=warehouse_id)
    if type_:
        q = q.filter_by(type=type_)
    return [(i.name, i.type, i.quantity) for i in q.all()]


def movements_by_name(s, name):
    rows = (s.query(Invoice.date, Invoice.type, InvoiceItem.quantity, Warehouse.name)
            .join(InvoiceItem, InvoiceItem.invoice_id == Invoice.id)
            .join(Warehouse, Warehouse.id == Invoice.warehouse_id)
            .filter(InvoiceItem.name == name)
            .order_by(Invoice.date)
            .all())
    return rows


def warehouses_sorted(s):
    return s.query(Warehouse).order_by(Warehouse.name).all()