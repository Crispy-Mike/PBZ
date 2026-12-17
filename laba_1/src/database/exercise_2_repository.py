from .DatabaseExecutor import database_executer

class Exercise_two_repository:
    def __init__(self):
        self.db = database_executer

    def create_all_databases(self):
        self.db.execute("DROP DATABASE IF EXISTS `ПРЕПОДАВАТЕЛЬ`")
        self.db.execute("CREATE DATABASE IF NOT EXISTS `ПРЕПОДАВАТЕЛЬ` DEFAULT CHARACTER SET utf8")
        self.db.execute("USE `ПРЕПОДАВАТЕЛЬ`")

        queries = [
            """CREATE TABLE IF NOT EXISTS `ПоставщикиS` (
                `П#` VARCHAR(3) NOT NULL,
                `ИмяП` VARCHAR(40) NOT NULL,
                `Статус` INT NOT NULL,
                `Город` VARCHAR(40) NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `ПоставщикиS` 
            (`П#`, `ИмяП`, `Статус`, `Город`) 
            VALUES 
            ('П1', 'Петров', 20, 'Москва'),
            ('П2', 'Синицин', 10, 'Таллинн'),
            ('П3', 'Федоров', 30, 'Таллинн'),
            ('П4', 'Чаянов', 20, 'Минск'),
            ('П5', 'Крюков', 30, 'Киев');""",

            """CREATE TABLE IF NOT EXISTS `ДеталиP` (
                `Д#` VARCHAR(3) NOT NULL,
                `ИмяД` VARCHAR(40) NOT NULL,
                `Цвет` VARCHAR(20) NOT NULL,
                `Размер` INT NOT NULL,
                `Город` VARCHAR(40) NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `ДеталиP` 
            (`Д#`, `ИмяД`, `Цвет`, `Размер`, `Город`) 
            VALUES 
            ('Д1', 'Болт', 'Красный', 12, 'Москва'),
            ('Д2', 'Гайка', 'Зеленая', 17, 'Минск'),
            ('Д3', 'Диск', 'Черный', 17, 'Вильнюс'),
            ('Д4', 'Диск', 'Черный', 14, 'Москва'),
            ('Д5', 'Корпус', 'Красный', 12, 'Минск'),
            ('Д6', 'Крышки', 'Красный', 19, 'Москва');""",

            """CREATE TABLE IF NOT EXISTS `ПроектыJ` (
                `ПР#` VARCHAR(3) NOT NULL,
                `ИмяПР` VARCHAR(40) NOT NULL,
                `Город` VARCHAR(40) NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `ПроектыJ` 
            (`ПР#`, `ИмяПР`, `Город`) 
            VALUES 
            ('ПР1', 'ИПР1', 'Минск'),
            ('ПР2', 'ИПР2', 'Таллинн'),
            ('ПР3', 'ИПР3', 'Псков'),
            ('ПР4', 'ИПР4', 'Псков'),
            ('ПР5', 'ИПР5', 'Москва'),
            ('ПР6', 'ИПР6', 'Саратов'),
            ('ПР7', 'ИПР7', 'Москва');""",

            """CREATE TABLE IF NOT EXISTS `Поставки` (
                `П#` VARCHAR(3) NOT NULL,
                `Д#` VARCHAR(3) NOT NULL,
                `ПР#` VARCHAR(3) NOT NULL,
                `S` INT NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `Поставки` 
            (`П#`, `Д#`, `ПР#`, `S`) 
            VALUES 
            ('П1', 'Д1', 'ПР1', 200),
            ('П1', 'Д1', 'ПР2', 700),
            ('П2', 'Д3', 'ПР1', 400),
            ('П2', 'Д2', 'ПР2', 200),
            ('П2', 'Д3', 'ПР3', 200),
            ('П2', 'Д3', 'ПР4', 500),
            ('П2', 'Д3', 'ПР5', 600),
            ('П2', 'Д3', 'ПР6', 400),
            ('П2', 'Д3', 'ПР7', 800),
            ('П2', 'Д5', 'ПР2', 100),
            ('П3', 'Д3', 'ПР1', 200),
            ('П3', 'Д4', 'ПР2', 500),
            ('П4', 'Д6', 'ПР3', 300),
            ('П4', 'Д6', 'ПР7', 300),
            ('П5', 'Д2', 'ПР2', 200),
            ('П5', 'Д2', 'ПР4', 100),
            ('П5', 'Д5', 'ПР5', 500),
            ('П5', 'Д5', 'ПР7', 100),
            ('П5', 'Д6', 'ПР2', 200),
            ('П5', 'Д1', 'ПР2', 100),
            ('П5', 'Д3', 'ПР4', 200),
            ('П5', 'Д4', 'ПР4', 800),
            ('П5', 'Д5', 'ПР4', 400),
            ('П5', 'Д6', 'ПР4', 500);"""
        ]

        for q in queries:
            self.db.execute(q)

    def query_task_5(self):
        query = """
            SELECT DISTINCT `Цвет`, `Город`
            FROM `ДеталиP`
        """
        return self.db.execute(query)

    def query_task_9(self):
        query = """
            SELECT DISTINCT `Д#`
            FROM `Поставки` sp
            JOIN `ПоставщикиS` s ON sp.`П#` = s.`П#`
            WHERE s.`Город` = 'Лондон'
        """
        return self.db.execute(query)

    def query_task_10(self):
        query = """
            SELECT DISTINCT `Д#`
            FROM `Поставки` sp
            JOIN `ПоставщикиS` s ON sp.`П#` = s.`П#`
            JOIN `ПроектыJ` j ON sp.`ПР#` = j.`ПР#`
            WHERE s.`Город` = 'Лондон' AND j.`Город` = 'Лондон'
        """
        return self.db.execute(query)

    def query_task_32(self):
        query = """
            SELECT DISTINCT `ПР#`
            FROM `Поставки` sp
            WHERE sp.`П#` = 'П1'
        """
        return self.db.execute(query)

    def query_task_26(self):
        query = """
            SELECT DISTINCT sp.`ПР#`
            FROM `Поставки` sp
            WHERE sp.`Д#` = 'Д1' AND sp.`S` > (
                SELECT MAX(sp2.`S`)
                FROM `Поставки` sp2
                WHERE sp2.`ПР#` = 'ПР1'
            )
        """
        return self.db.execute(query)

    def query_task_28(self):
        query = """
            SELECT DISTINCT sp.`ПР#`
            FROM `Поставки` sp
            WHERE sp.`ПР#` NOT IN (
                SELECT sp2.`ПР#`
                FROM `Поставки` sp2
                JOIN `ДеталиP` p ON sp2.`Д#` = p.`Д#`
                JOIN `ПоставщикиS` s ON sp2.`П#` = s.`П#`
                WHERE p.`Цвет` = 'Красный' AND s.`Город` = 'Лондон'
            )
        """
        return self.db.execute(query)

    def query_task_8(self):
        query = """
            SELECT DISTINCT sp.`П#`, sp.`Д#`, sp.`ПР#`
            FROM `Поставки` sp
            JOIN `ПоставщикиS` s ON sp.`П#` = s.`П#`
            JOIN `ДеталиP` p ON sp.`Д#` = p.`Д#`
            JOIN `ПроектыJ` j ON sp.`ПР#` = j.`ПР#`
            WHERE NOT (
                s.`Город` = p.`Город` OR
                s.`Город` = j.`Город` OR
                p.`Город` = j.`Город`
            )
        """
        return self.db.execute(query)

    def query_task_15(self):
        query = """
            SELECT COUNT(DISTINCT sp.`ПР#`)
            FROM `Поставки` sp
            WHERE sp.`П#` = 'П1'
        """
        return self.db.execute(query)

    def query_task_13(self):
        query = """
            SELECT DISTINCT sp.`ПР#`
            FROM `Поставки` sp
            JOIN `ПоставщикиS` s ON sp.`П#` = s.`П#`
            JOIN `ПроектыJ` j ON sp.`ПР#` = j.`ПР#`
            WHERE s.`Город` != j.`Город`
        """
        return self.db.execute(query)

    def query_task_34(self):
        query = """
            SELECT DISTINCT sp.`Д#`
            FROM `Поставки` sp
            JOIN `ПоставщикиS` s ON sp.`П#` = s.`П#`
            JOIN `ПроектыJ` j ON sp.`ПР#` = j.`ПР#`
            WHERE s.`Город` = 'Лондон' OR j.`Город` = 'Лондон'
        """
        return self.db.execute(query)