from model import (init_db, ensure_demo_data,
                   get_session, all_warehouses, all_inventories, all_invoices)
from interface import run


if __name__ == "__main__":
    init_db()
    ensure_demo_data()  # загружает demo-данные, если база пуста
    s = get_session()
    print(f"Данные в БД: {len(all_warehouses(s))} складов, "
          f"{len(all_inventories(s))} позиций инвентаря, "
          f"{len(all_invoices(s))} накладных.")
    print("Запуск интерфейса...")
    run()