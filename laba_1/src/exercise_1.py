from database.exercise_1_repository import Exercise_one_repository
from database.DatabaseConnection import database_connection

def exercise_1():
    repo = Exercise_one_repository()

    print("Создаем базу данных и заполняем таблицы...")
    repo.create_all_databases()
    print("База данных создана и заполнена!")

    print("\n--- 1.1 Полная информация обо всех преподавателях ---")
    teachers = repo.query1_1()
    for row in teachers:
        print(row)

    print("\n--- 1.2 Информация о группах на специальности ЭВМ ---")
    groups_evm = repo.query1_2()
    for row in groups_evm:
        print(row)

    print("\n--- 1.3 Личный номер преподавателя и аудитории для предмета 18П ---")
    auditoriums_18p = repo.query1_3()
    for row in auditoriums_18p:
        print(row)

    print("\n--- 1.4 Номера и названия предметов, которые ведут Костин ---")
    kostin_subjects = repo.query1_4()
    for row in kostin_subjects:
        print(row)

    print("\n--- 1.5 Номер группы, в которой ведет преподаватель Фролов ---")
    frolov_groups = repo.query1_5()
    for row in frolov_groups:
        print(row)

    print("\n--- 1.6 Информация о предметах на специальности АСОИ ---")
    asoi_subjects = repo.query1_6()
    for row in asoi_subjects:
        print(row)

    print("\n--- 1.7 Информация о преподавателях на специальности АСОИ ---")
    asoi_teachers = repo.query1_7()
    for row in asoi_teachers:
        print(row)

    print("\n--- 1.8 Фамилии преподавателей, которые ведут в аудитории 210 ---")
    teachers_210 = repo.query1_8()
    for row in teachers_210:
        print(row)

    print("\n--- 1.9 Названия предметов и групп в аудиториях 100-200 ---")
    subjects_groups = repo.query1_9()
    for row in subjects_groups:
        print(row)

    print("\n--- 1.10 Пары номеров групп с одной специальности ---")
    group_pairs = repo.query1_10()
    for row in group_pairs:
        print(row)

    print("\n--- 1.11 Общее количество студентов на специальности ЭВМ ---")
    total_students = repo.query1_11()
    print(total_students)

    print("\n--- 1.12 Номера преподавателей, обучающих студентов по специальности ЭВМ ---")
    teachers_evm_12 = repo.query1_12()
    for row in teachers_evm_12:
        print(row)

    print("\n--- 1.13 Номера предметов, изучаемых всеми группами ---")
    all_group_subjects = repo.query1_13()
    for row in all_group_subjects:
        print(row)

    print("\n--- 1.14 Фамилии преподавателей, преподающих те же предметы, что и преподаватель 14П ---")
    same_subject_teachers = repo.query1_14()
    for row in same_subject_teachers:
        print(row)
    print("\n--- 1.15 Фамилии преподавателей, которые ведут предметы на специальности ЭВМ ---")
    teachers_evm_15 = repo.query1_15()
    for row in teachers_evm_15:
        print(row)

    print("\n--- 1.16 Фамилии преподавателей, которые ведут предмет 18П ---")
    teachers_18p = repo.query1_16()
    for row in teachers_18p:
        print(row)

    print("\n--- 1.17 Фамилия преподавателя, который ведет предмет Мини ЭВМ ---")
    teacher_mini_evm = repo.query1_17()
    for row in teacher_mini_evm:
        print(row)

    print("\n--- 1.18 Номера преподавателей, которые ведут в аудитории 112 ---")
    teachers_112 = repo.query1_18()
    for row in teachers_112:
        print(row)

    print("\n--- 1.19 Фамилии преподавателей, которые ведут в аудитории 220 ---")
    teachers_220 = repo.query1_19()
    for row in teachers_220:
        print(row)

    print("\n--- 1.20 Фамилии старост, которые ведут занятия в аудитории 210 ---")
    starostas_210 = repo.query1_20()
    for row in starostas_210:
        print(row)

    print("\n--- 1.21 Фамилии преподавателей на спец. АСОИ в аудитории 210 ---")
    teachers_asoi_210 = repo.query1_21()
    for row in teachers_asoi_210:
        print(row)

    print("\n--- 1.22 Фамилии преподавателей на спец. ЭВМ в аудитории 112 ---")
    teachers_evm_112 = repo.query1_22()
    for row in teachers_evm_112:
        print(row)

    print("\n--- 1.23 Фамилии преподавателей в аудиториях 112 и 210 ---")
    teachers_112_210 = repo.query1_23()
    for row in teachers_112_210:
        print(row)

    print("\n--- 1.24 Фамилии преподавателей и старост, которые ведут в аудитории 210 ---")
    teachers_starostas_210 = repo.query1_24()
    for row in teachers_starostas_210:
        print(row)

    print("\n--- 1.25 Фамилии преподавателей на спец. ЭВМ, ведущие предметы с часами > 50 ---")
    teachers_evm_50 = repo.query1_25()
    for row in teachers_evm_50:
        print(row)

    print("\n--- 1.26 Фамилии преподавателей, ведущие занятия в аудиториях 100-200 ---")
    teachers_100_200 = repo.query1_26()
    for row in teachers_100_200:
        print(row)

    database_connection.close_connection()




if __name__ == '__main__':
    exercise_1()
