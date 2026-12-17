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


DB_PATH = str(Path(__file__).parent / "laba2.db")
engine = create_engine(f"sqlite:///{DB_PATH}", echo=False)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)


def get_session():
    return SessionLocal()