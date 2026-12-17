import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from model import (
    get_session,
    all_warehouses, add_warehouse, update_warehouse, delete_warehouse,
    all_inventories, add_inventory, update_inventory, delete_inventory,
    all_invoices, add_invoice, update_invoice, delete_invoice,
    inv_by_type_and_warehouse, movements_by_name, warehouses_sorted,
)


class TableWindow(tk.Toplevel):

    def __init__(self, master, title, columns, widths):
        super().__init__(master)
        self.title(title)
        self.geometry("900x480")
        self.columns = columns
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for c, w in zip(columns, widths):
            self.tree.heading(c, text=c)
            self.tree.column(c, width=w)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.btn_frame = tk.Frame(self)
        self.btn_frame.pack(pady=5)

    def refresh(self):  # переопределяется в наследниках
        pass

    def selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Внимание", "Выберите запись!")
            return None
        return self.tree.item(sel[0])["values"][0]


# ======================================================================
# ОКНО «Склады»
# ======================================================================
class WarehouseWindow(TableWindow):
    def __init__(self, master, session):
        super().__init__(master, "Склады", ("id", "number", "name", "phone"),
                         (50, 100, 250, 150))
        self.session = session
        tk.Button(self.btn_frame, text="Добавить", command=self.add_edit).pack(side="left", padx=5)
        tk.Button(self.btn_frame, text="Изменить", command=lambda: self.add_edit(True)).pack(side="left", padx=5)
        tk.Button(self.btn_frame, text="Удалить", command=self.delete).pack(side="left", padx=5)
        self.refresh()

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for w in all_warehouses(self.session):
            self.tree.insert("", "end", values=(w.id, w.number, w.name, w.phone or ""))

    def add_edit(self, editing=False):
        wid = self.selected_id() if editing else None
        w = self.session.get(__import__("model").Warehouse, wid) if wid else None
        dlg = WhDialog(self, w)
        self.wait_window(dlg)
        if dlg.result:
            if w:
                update_warehouse(self.session, w.id, *dlg.result)
            else:
                add_warehouse(self.session, *dlg.result)
            self.refresh()

    def delete(self):
        wid = self.selected_id()
        if wid and messagebox.askyesno("Подтверждение", "Удалить склад?"):
            delete_warehouse(self.session, wid)
            self.refresh()


class WhDialog(tk.Toplevel):
    def __init__(self, master, warehouse=None):
        super().__init__(master)
        self.title("Склад" if not warehouse else "Редактирование склада")
        self.geometry("320x170")
        self.transient(master)
        self.grab_set()
        self.result = None

        labels = ["Номер", "Название", "Телефон"]
        self.entries = []
        for i, lab in enumerate(labels):
            tk.Label(self, text=f"{lab}:").grid(row=i, column=0, padx=5, pady=5, sticky="e")
            e = tk.Entry(self)
            e.grid(row=i, column=1, padx=5, pady=5, sticky="we")
            self.entries.append(e)

        if warehouse:
            self.entries[0].insert(0, warehouse.number)
            self.entries[1].insert(0, warehouse.name)
            self.entries[2].insert(0, warehouse.phone or "")

        tk.Button(self, text="OK", command=self.save, width=12).grid(row=3, column=0, pady=10)
        tk.Button(self, text="Отмена", command=self.destroy, width=12).grid(row=3, column=1)

    def save(self):
        vals = [e.get().strip() for e in self.entries]
        if not vals[0] or not vals[1]:
            messagebox.showerror("Ошибка", "Заполните номер и название!")
            return
        self.result = vals
        self.destroy()


# ======================================================================
# ОКНО «Инвентарь»
# ======================================================================
class InventoryWindow(TableWindow):
    def __init__(self, master, session):
        super().__init__(master, "Инвентарь", ("id", "name", "type", "quantity", "warehouse"),
                         (50, 200, 150, 100, 200))
        self.session = session
        tk.Button(self.btn_frame, text="Добавить", command=self.add_edit).pack(side="left", padx=5)
        tk.Button(self.btn_frame, text="Изменить", command=lambda: self.add_edit(True)).pack(side="left", padx=5)
        tk.Button(self.btn_frame, text="Удалить", command=self.delete).pack(side="left", padx=5)
        self.refresh()

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for i in all_inventories(self.session):
            self.tree.insert("", "end", values=(
                i.id, i.name, i.type, i.quantity,
                i.warehouse.name if i.warehouse else ""))

    def add_edit(self, editing=False):
        iid = self.selected_id() if editing else None
        inv = self.session.get(__import__("model").Inventory, iid) if iid else None
        dlg = InvDialog(self, self.session, inv)
        self.wait_window(dlg)
        if dlg.result:
            if inv:
                update_inventory(self.session, inv.id, *dlg.result)
            else:
                add_inventory(self.session, *dlg.result)
            self.refresh()

    def delete(self):
        iid = self.selected_id()
        if iid and messagebox.askyesno("Подтверждение", "Удалить позицию инвентаря?"):
            delete_inventory(self.session, iid)
            self.refresh()


class InvDialog(tk.Toplevel):
    TYPES = ["спецодежда", "инструменты", "подсобные средства", "расходные материалы"]

    def __init__(self, master, session, inventory=None):
        super().__init__(master)
        self.title("Инвентарь" if not inventory else "Редактирование инвентаря")
        self.geometry("360x200")
        self.transient(master)
        self.grab_set()
        self.session = session
        self.result = None
        self.warehouses = all_warehouses(session)
        wh_names = [w.name for w in self.warehouses]

        tk.Label(self, text="Наименование:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.e_name = tk.Entry(self)
        self.e_name.grid(row=0, column=1, padx=5, pady=5, sticky="we")

        tk.Label(self, text="Тип:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.e_type = ttk.Combobox(self, values=self.TYPES)
        self.e_type.grid(row=1, column=1, padx=5, pady=5, sticky="we")

        tk.Label(self, text="Количество:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.e_qty = tk.Entry(self)
        self.e_qty.grid(row=2, column=1, padx=5, pady=5, sticky="we")

        tk.Label(self, text="Склад:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.e_wh = ttk.Combobox(self, values=wh_names, state="readonly")
        self.e_wh.grid(row=3, column=1, padx=5, pady=5, sticky="we")

        if inventory:
            self.e_name.insert(0, inventory.name)
            self.e_type.set(inventory.type)
            self.e_qty.insert(0, str(inventory.quantity))
            if inventory.warehouse:
                self.e_wh.set(inventory.warehouse.name)

        tk.Button(self, text="OK", command=self.save, width=12).grid(row=4, column=0, pady=10)
        tk.Button(self, text="Отмена", command=self.destroy, width=12).grid(row=4, column=1)

    def save(self):
        name = self.e_name.get().strip()
        type_ = self.e_type.get().strip()
        try:
            qty = int(self.e_qty.get())
        except ValueError:
            qty = 0
        wh = next((w for w in self.warehouses if w.name == self.e_wh.get()), None)
        if not name or not type_ or wh is None:
            messagebox.showerror("Ошибка", "Заполните все поля!")
            return
        self.result = (name, type_, qty, wh.id)
        self.destroy()


# ======================================================================
# ОКНО «Накладные»
# ======================================================================
class InvoiceWindow(TableWindow):
    def __init__(self, master, session):
        super().__init__(master, "Накладные (приход/расход)",
                         ("id", "date", "type", "employee", "warehouse", "items"),
                         (50, 100, 80, 220, 200, 320))
        self.session = session
        tk.Button(self.btn_frame, text="Добавить", command=self.add_edit).pack(side="left", padx=5)
        tk.Button(self.btn_frame, text="Изменить", command=lambda: self.add_edit(True)).pack(side="left", padx=5)
        tk.Button(self.btn_frame, text="Удалить", command=self.delete).pack(side="left", padx=5)
        self.refresh()

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for inv in all_invoices(self.session):
            items_str = ", ".join(
                f"{item.name} — {item.quantity}" for item in inv.items
            )
            self.tree.insert("", "end", values=(
                inv.id, inv.date, inv.type, inv.employee_name,
                inv.warehouse.name if inv.warehouse else "",
                items_str))

    def add_edit(self, editing=False):
        iid = self.selected_id() if editing else None
        inv = self.session.get(__import__("model").Invoice, iid) if iid else None
        dlg = InvDialog2(self, self.session, inv)
        self.wait_window(dlg)
        if dlg.result:
            date_, type_, name, pos, wh_id, items = dlg.result
            if inv:
                update_invoice(self.session, inv.id, date_, type_, name, pos, wh_id, items)
            else:
                add_invoice(self.session, date_, type_, name, pos, wh_id, items)
            self.refresh()

    def delete(self):
        iid = self.selected_id()
        if iid and messagebox.askyesno("Подтверждение", "Удалить накладную?"):
            delete_invoice(self.session, iid)
            self.refresh()


class InvDialog2(tk.Toplevel):
    """Диалог добавления/редактирования накладной с позициями."""

    def __init__(self, master, session, invoice=None):
        super().__init__(master)
        self.title("Накладная" if not invoice else "Редактирование накладной")
        self.geometry("480x460")
        self.transient(master)
        self.grab_set()
        self.session = session
        self.result = None
        self.warehouses = all_warehouses(session)
        wh_names = [w.name for w in self.warehouses]

        # Поля верхней части
        tk.Label(self, text="Дата:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.e_date = DateEntry(self, date_pattern="dd.mm.yyyy")
        self.e_date.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        tk.Label(self, text="Тип:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.e_type = ttk.Combobox(self, values=["приход", "расход"], state="readonly")
        self.e_type.set("приход")
        self.e_type.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        tk.Label(self, text="ФИО сотрудника:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.e_name = tk.Entry(self)
        self.e_name.grid(row=2, column=1, padx=5, pady=5, sticky="we")

        tk.Label(self, text="Должность:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.e_pos = tk.Entry(self)
        self.e_pos.grid(row=3, column=1, padx=5, pady=5, sticky="we")

        tk.Label(self, text="Склад:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
        self.e_wh = ttk.Combobox(self, values=wh_names, state="readonly")
        self.e_wh.grid(row=4, column=1, padx=5, pady=5, sticky="we")

        if invoice:
            self.e_date.set_date(invoice.date)
            self.e_type.set(invoice.type)
            self.e_name.insert(0, invoice.employee_name)
            self.e_pos.insert(0, invoice.employee_position or "")
            if invoice.warehouse:
                self.e_wh.set(invoice.warehouse.name)

        # Таблица позиций
        self.tree = ttk.Treeview(self, columns=("name", "quantity"), show="headings", height=7)
        self.tree.heading("name", text="Наименование")
        self.tree.heading("quantity", text="Кол-во")
        self.tree.column("name", width=280)
        self.tree.column("quantity", width=80)
        self.tree.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

        if invoice:
            for item in invoice.items:
                self.tree.insert("", "end", values=(item.name, item.quantity))

        btns = tk.Frame(self)
        btns.grid(row=6, column=0, columnspan=2)
        tk.Button(btns, text="Добавить позицию", command=self.add_item).pack(side="left", padx=5)
        tk.Button(btns, text="Удалить позицию", command=self.del_item).pack(side="left", padx=5)
        tk.Button(btns, text="OK", command=self.save, width=10).pack(side="left", padx=15)
        tk.Button(btns, text="Отмена", command=self.destroy, width=10).pack(side="left", padx=5)

    def add_item(self):
        dlg = tk.Toplevel(self)
        dlg.title("Позиция")
        dlg.geometry("260x130")
        dlg.transient(self)
        dlg.grab_set()

        tk.Label(dlg, text="Наименование:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        e_name = tk.Entry(dlg)
        e_name.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(dlg, text="Количество:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        e_qty = tk.Entry(dlg)
        e_qty.grid(row=1, column=1, padx=5, pady=5)

        def ok():
            name = e_name.get().strip()
            try:
                qty = int(e_qty.get())
            except ValueError:
                qty = 0
            if name and qty > 0:
                self.tree.insert("", "end", values=(name, qty))
                dlg.destroy()

        tk.Button(dlg, text="OK", command=ok).grid(row=2, column=0, pady=8)
        tk.Button(dlg, text="Отмена", command=dlg.destroy).grid(row=2, column=1)

    def del_item(self):
        sel = self.tree.selection()
        if sel:
            self.tree.delete(sel[0])

    def save(self):
        type_ = self.e_type.get()
        name = self.e_name.get().strip()
        pos = self.e_pos.get().strip()
        wh = next((w for w in self.warehouses if w.name == self.e_wh.get()), None)
        items = [(self.tree.item(r)["values"][0], int(self.tree.item(r)["values"][1]))
                 for r in self.tree.get_children()]
        if not name or wh is None or not items:
            messagebox.showerror("Ошибка", "Заполните все поля и добавьте позиции!")
            return
        self.result = (self.e_date.get_date(), type_, name, pos, wh.id, items)
        self.destroy()


# ======================================================================
# ОКНА ЗАПРОСОВ
# ======================================================================
class Query1Window(tk.Toplevel):
    """Инвентарь заданного типа на заданном складе."""

    def __init__(self, master, session):
        super().__init__(master)
        self.title("Инвентарь по типу и складу")
        self.geometry("620x450")
        self.session = session
        self.warehouses = all_warehouses(session)

        top = tk.Frame(self)
        top.pack(pady=8)
        tk.Label(top, text="Склад:").pack(side="left")
        self.cb_wh = ttk.Combobox(top, values=[w.name for w in self.warehouses], state="readonly", width=25)
        self.cb_wh.pack(side="left", padx=5)
        tk.Label(top, text="Тип:").pack(side="left")
        self.cb_type = ttk.Combobox(top, values=[""] + InvDialog.TYPES, width=18)
        self.cb_type.set("")
        self.cb_type.pack(side="left", padx=5)
        tk.Button(top, text="Показать", command=self.run).pack(side="left", padx=5)

        self.tree = ttk.Treeview(self, columns=("name", "type", "quantity"), show="headings")
        self.tree.heading("name", text="Наименование")
        self.tree.heading("type", text="Тип")
        self.tree.heading("quantity", text="Количество")
        self.tree.column("name", width=250)
        self.tree.column("type", width=160)
        self.tree.column("quantity", width=100)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def run(self):
        wh = next((w for w in self.warehouses if w.name == self.cb_wh.get()), None)
        if wh is None:
            messagebox.showwarning("Внимание", "Выберите склад!")
            return
        self.tree.delete(*self.tree.get_children())
        for row in inv_by_type_and_warehouse(self.session, self.cb_type.get(), wh.id):
            self.tree.insert("", "end", values=row)


class Query2Window(tk.Toplevel):
    """Все приходы и расходы инвентаря заданного наименования."""

    def __init__(self, master, session):
        super().__init__(master)
        self.title("Приходы и расходы инвентаря")
        self.geometry("720x450")
        self.session = session

        top = tk.Frame(self)
        top.pack(pady=8)
        tk.Label(top, text="Наименование:").pack(side="left")
        self.e_name = tk.Entry(top, width=30)
        self.e_name.pack(side="left", padx=5)
        tk.Button(top, text="Показать", command=self.run).pack(side="left", padx=5)

        self.tree = ttk.Treeview(self, columns=("date", "type", "name", "quantity", "warehouse"),
                                 show="headings")
        self.tree.heading("date", text="Дата")
        self.tree.heading("type", text="Тип")
        self.tree.heading("name", text="Наименование")
        self.tree.heading("quantity", text="Кол-во")
        self.tree.heading("warehouse", text="Склад")
        for c, w in (("date", 100), ("type", 80), ("name", 200), ("quantity", 80), ("warehouse", 200)):
            self.tree.column(c, width=w)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def run(self):
        name = self.e_name.get().strip()
        if not name:
            messagebox.showwarning("Внимание", "Введите наименование!")
            return
        self.tree.delete(*self.tree.get_children())
        for row in movements_by_name(self.session, name):
            self.tree.insert("", "end", values=row)


class Query3Window(tk.Toplevel):
    """Склады, отсортированные по названию."""

    def __init__(self, master, session):
        super().__init__(master)
        self.title("Склады (сортировка по названию)")
        self.geometry("700x400")
        self.session = session

        self.tree = ttk.Treeview(self, columns=("id", "number", "name", "phone"), show="headings")
        for c, w in (("id", 50), ("number", 120), ("name", 300), ("phone", 180)):
            self.tree.heading(c, text=c)
            self.tree.column(c, width=w)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        for w in warehouses_sorted(self.session):
            self.tree.insert("", "end", values=(w.id, w.number, w.name, w.phone or ""))


# ======================================================================
# ГЛАВНОЕ ОКНО
# ======================================================================
class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.session = get_session()
        self.title("Учет инвентаря на складах предприятия — Вариант 2")
        self.geometry("500x420")
        self.configure(bg="#f0f0f0")

        tk.Label(self, text="Учет инвентаря на складах предприятия",
                 font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=15)

        items = [
            ("Склады", WarehouseWindow),
            ("Инвентарь", InventoryWindow),
            ("Накладные (приход/расход)", InvoiceWindow),
            ("Запрос: инвентарь по типу и складу", Query1Window),
            ("Запрос: приходы/расходы по наименованию", Query2Window),
            ("Запрос: склады по названию", Query3Window),
        ]

        for text, cls in items:
            tk.Button(self, text=text, width=40, height=2, bg="#4a90d9", fg="white",
                      command=lambda c=cls: c(self, self.session)).pack(pady=4)

        tk.Button(self, text="Выход", width=40, height=2, bg="#d9534f", fg="white",
                  command=self.destroy).pack(pady=4)


def run():
    try:
        import tkcalendar  # noqa
    except ImportError:
        messagebox.showerror("Ошибка", "Установите tkcalendar:  pip install tkcalendar")
        return
    # Перед открытием окна: создать таблицы и загрузить demo-данные,
    # если база пуста — чтобы интерфейс не показывал пустые таблицы
    from model import init_db, ensure_demo_data
    init_db()
    ensure_demo_data()
    MainWindow().mainloop()