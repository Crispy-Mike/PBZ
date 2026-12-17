from database.exercise_2_repository import Exercise_two_repository
from database.DatabaseConnection import database_connection

def exercise_2():
    repo = Exercise_two_repository()

    # Создаем базу данных S-P-J
    print("Создаем базу данных для Задания 2...")
    repo.create_all_databases()
    print("База данных создана и заполнена!")

    # Выполняем запросы
    print("\n--- Задача 5: Сочетания цвета деталей и города ---")
    task_5 = repo.query_task_5()
    for row in task_5:
        print(row)

    print("\n--- Задача 9: Номера деталей, поставляемых поставщиком в Лондоне ---")
    task_9 = repo.query_task_9()
    for row in task_9:
        print(row)

    print("\n--- Задача 10: Номера деталей, поставляемых поставщиком в Лондоне для проекта в Лондоне ---")
    task_10 = repo.query_task_10()
    for row in task_10:
        print(row)

    print("\n--- Задача 32: Номера проектов, обеспечиваемых по крайней мере всеми деталями поставщика П1 ---")
    task_32 = repo.query_task_32()
    for row in task_32:
        print(row)

    print("\n--- Задача 26: Номера проектов, для которых среднее количество поставляемых деталей Д1 больше, чем наибольшее количество любых деталей, поставляемых для проекта ПР1 ---")
    task_26 = repo.query_task_26()
    for row in task_26:
        print(row)

    print("\n--- Задача 28: Номера проектов, для которых не поставляются красные детали поставщиками из Лондона ---")
    task_28 = repo.query_task_28()
    for row in task_28:
        print(row)

    print("\n--- Задача 8: Тройки П#, Д#, ПР#, для которых никакие из двух выводимых поставщиков, деталей и проектов не размещены в одном городе ---")
    task_8 = repo.query_task_8()
    for row in task_8:
        print(row)

    print("\n--- Задача 15: Общее число проектов, обеспечиваемых поставщиком П1 ---")
    task_15 = repo.query_task_15()
    print(task_15)

    print("\n--- Задача 13: Номера проектов, обеспечиваемых по крайней мере одним поставщиком не из того же города ---")
    task_13 = repo.query_task_13()
    for row in task_13:
        print(row)

    print("\n--- Задача 34: Номера деталей, поставляемых либо лондонским поставщиком, либо для лондонского проекта ---")
    task_34 = repo.query_task_34()
    for row in task_34:
        print(row)

    # Zакрываем соединение
    database_connection.close_connection()


if __name__ == '__main__':
    exercise_2()