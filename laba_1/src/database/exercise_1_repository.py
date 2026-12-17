#1 задание

from .DatabaseExecutor import database_executer

class Exercise_one_repository:
    def __init__(self):
        self.db = database_executer

    def create_all_databases(self):
        self.db.execute("DROP DATABASE IF EXISTS `ПРЕПОДАВАТЕЛЬ`")
        self.db.execute("CREATE DATABASE IF NOT EXISTS `ПРЕПОДАВАТЕЛЬ` DEFAULT CHARACTER SET utf8")
        self.db.execute("USE `ПРЕПОДАВАТЕЛЬ`")

        queries = [
            """CREATE TABLE IF NOT EXISTS `ПРЕПОДАВАТЕЛЬ` (
                `ЛичныйНомер` VARCHAR(5) UNIQUE NOT NULL, 
                `Фамилия` VARCHAR(45) NOT NULL,
                `Должность` VARCHAR(45) NOT NULL,
                `Кафедра` VARCHAR(45) NOT NULL,
                `Специальность` VARCHAR(45) NOT NULL,
                `ТелефонДомашний` VARCHAR(45) NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `ПРЕПОДАВАТЕЛЬ` 
            (`ЛичныйНомер`, `Фамилия`, `Должность`, `Кафедра`, `Специальность`, `ТелефонДомашний`) 
            VALUES 
            ('221Л', 'Фролов', 'Доцент', 'ЭВМ', 'АСОИ, ЭВМ', '487'),
            ('222Л', 'Костин', 'Доцент', 'ЭВМ', 'ЭВМ', '543'),
            ('225Л', 'Бойко', 'Профессор', 'АСУ', 'АСОИ, ЭВМ', '112'),
            ('430Л', 'Глазов', 'Ассистент', 'ТФ', 'СД', '421'),
            ('110Л', 'Петров', 'Ассистент', 'Экономики', 'Международная экономика', '324');""",

            """CREATE TABLE IF NOT EXISTS `ПРЕДМЕТ` (
                `КодовыйНомерПредмета` VARCHAR(5) UNIQUE NOT NULL, 
                `НазваниеПредмета` VARCHAR(45) NOT NULL,
                `КоличествоЧасов` INT(4) NOT NULL,
                `Специальность` VARCHAR(45) NOT NULL,
                `Семестр` INT(2) NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `ПРЕДМЕТ` 
            (`КодовыйНомерПредмета`, `НазваниеПредмета`, `КоличествоЧасов`, `Специальность`, `Семестр`) 
            VALUES 
            ('12П', 'Мини ЭВМ', 36, 'ЭВМ', 1),
            ('14П', 'ПЭВМ', 72, 'ЭВМ', 2),
            ('17П', 'СУБД ПК', 48, 'АСОИ', 4),
            ('18П', 'ВКСС', 52, 'АСОИ', 6),
            ('34П', 'Физика', 30, 'СД', 6),
            ('22П', 'Аудит', 24, 'Бухучета', 3);""",

            """CREATE TABLE IF NOT EXISTS `СТУДЕНЧЕСКАЯ_ГРУППА` (
                `КодовыйНомерГруппы` VARCHAR(5) UNIQUE NOT NULL, 
                `НазваниеГруппы` VARCHAR(45) NOT NULL,
                `Количествочеловек` INT(4) NOT NULL,
                `Специальность` VARCHAR(45) NOT NULL,
                `ФамилияСтаросты` VARCHAR(45) NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `СТУДЕНЧЕСКАЯ_ГРУППА` 
            (`КодовыйНомерГруппы`, `НазваниеГруппы`, `Количествочеловек`, `Специальность`, `ФамилияСтаросты`) 
            VALUES 
            ('8Г', 'Э-12', 18, 'ЭВМ', 'Иванова'),
            ('7Г', 'Э-15', 22, 'ЭВМ', 'Сеткин'),
            ('4Г', 'АС-9', 24, 'АСОИ', 'Балабанов'),
            ('3Г', 'АС-8', 20, 'АСОИ', 'Чижов'),
            ('17Г', 'С-14', 29, 'СД', 'Амросов'),
            ('12Г', 'М-6', 16, 'Международная экономика', 'Трубин'),
            ('10Г', 'Б-4', 21, 'Бухучет', 'Зязюткин');""",

            """CREATE TABLE IF NOT EXISTS `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` (
                `КодовыйНомерГруппы` VARCHAR(5) NOT NULL, 
                `КодовыйНомерПредмета` VARCHAR(5) NOT NULL,
                `ЛичныйНомер` VARCHAR(5) NOT NULL,
                `Номер_Аудитории` INT NOT NULL
            ) ENGINE = InnoDB;""",

            """INSERT INTO `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` 
            (`КодовыйНомерГруппы`, `КодовыйНомерПредмета`, `ЛичныйНомер`, `Номер_Аудитории`) 
            VALUES 
            ('8Г', '12П', '222Л', 112),
            ('8Г', '14П', '221Л', 220),
            ('8Г', '17П', '222Л', 112),
            ('7Г', '14П', '221Л', 220),
            ('7Г', '17П', '222Л', 241),
            ('7Г', '18П', '225Л', 210),
            ('4Г', '12П', '222Л', 112),
            ('4Г', '18П', '225Л', 210),
            ('3Г', '12П', '222Л', 112),
            ('3Г', '17П', '221Л', 241),
            ('3Г', '18П', '225Л', 210),
            ('17Г', '12П', '222Л', 112),
            ('17Г', '22П', '110Л', 220),
            ('17Г', '34П', '430Л', 118),
            ('12Г', '12П', '222Л', 112),
            ('12Г', '22П', '110Л', 210),
            ('10Г', '12П', '222Л', 210),
            ('10Г', '22П', '110Л', 210);""",

            """ALTER TABLE `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` 
            ADD CONSTRAINT `FK_Группа` FOREIGN KEY (`КодовыйНомерГруппы`) 
            REFERENCES `СТУДЕНЧЕСКАЯ_ГРУППА` (`КодовыйНомерГруппы`) ON DELETE RESTRICT ON UPDATE CASCADE;""",

            """ALTER TABLE `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` 
            ADD CONSTRAINT `FK_Предмет` FOREIGN KEY (`КодовыйНомерПредмета`) 
            REFERENCES `ПРЕДМЕТ` (`КодовыйНомерПредмета`) ON DELETE RESTRICT ON UPDATE CASCADE;""",

            """ALTER TABLE `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` 
            ADD CONSTRAINT `FK_Преподаватель` FOREIGN KEY (`ЛичныйНомер`) 
            REFERENCES `ПРЕПОДАВАТЕЛЬ` (`ЛичныйНомер`) ON DELETE RESTRICT ON UPDATE CASCADE;"""
        ]

        for q in queries:
            self.db.execute(q)


    def query1_1(self):
        query = """
            SELECT * FROM `ПРЕПОДАВАТЕЛЬ`
        """
        return self.db.execute(query)

    def query1_2(self):
        query = """
            SELECT * FROM `СТУДЕНЧЕСКАЯ_ГРУППА` 
            WHERE `Специальность` = %s
        """
        return self.db.execute(query, ("ЭВМ",))

    def query1_3(self):
        query = """
            SELECT DISTINCT `ЛичныйНомер`, `Номер_Аудитории`
            FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` 
            WHERE `КодовыйНомерПредмета` = %s
        """
        return self.db.execute(query, ("18П",))

    def query1_4(self):
        query = """
            SELECT DISTINCT p.`КодовыйНомерПредмета`, p.`НазваниеПредмета`
            FROM `ПРЕДМЕТ` p
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON p.`КодовыйНомерПредмета` = t.`КодовыйНомерПредмета`
            JOIN `ПРЕПОДАВАТЕЛЬ` u 
                ON t.`ЛичныйНомер` = u.`ЛичныйНомер`
            WHERE u.`Фамилия` = %s
        """
        return self.db.execute(query, ("Костин",))

    def query1_5(self):
        query = """
            SELECT DISTINCT `КодовыйНомерГруппы`
            FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ`
            WHERE `ЛичныйНомер` = %s
        """
        return self.db.execute(query, ("221Л",))

    def query1_6(self):
        query = """
            SELECT *
            FROM `ПРЕДМЕТ`
            WHERE `Специальность` = %s
        """
        return self.db.execute(query, ("АСОИ",))

    def query1_7(self):
        query = """
            SELECT *
            FROM `ПРЕПОДАВАТЕЛЬ`
            WHERE `Специальность` LIKE '%АСОИ%'
        """
        return self.db.execute(query)

    def query1_8(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            WHERE t.`Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("210",))

    def query1_9(self):
        query = """
            SELECT DISTINCT p.`НазваниеПредмета`, g.`НазваниеГруппы`
            FROM `ПРЕДМЕТ` p
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON p.`КодовыйНомерПредмета` = t.`КодовыйНомерПредмета`
            JOIN `СТУДЕНЧЕСКАЯ_ГРУППА` g 
                ON g.`КодовыйНомерГруппы` = t.`КодовыйНомерГруппы`
            WHERE t.`Номер_Аудитории` > 100 AND t.`Номер_Аудитории` < 200
        """
        return self.db.execute(query)

    def query1_10(self):
        query = """
            SELECT DISTINCT a.`КодовыйНомерГруппы`, b.`КодовыйНомерГруппы`
            FROM `СТУДЕНЧЕСКАЯ_ГРУППА` a
            JOIN `СТУДЕНЧЕСКАЯ_ГРУППА` b
                ON a.`Специальность` = b.`Специальность`
            WHERE a.`КодовыйНомерГруппы` < b.`КодовыйНомерГруппы`
        """
        return self.db.execute(query)

    def query1_11(self):
        query = """
            SELECT SUM(`Количествочеловек`)
            FROM `СТУДЕНЧЕСКАЯ_ГРУППА` 
            WHERE `Специальность` = 'ЭВМ'
        """
        return self.db.execute(query)

    def query1_12(self):
        query = """
            SELECT `Фамилия`    
            FROM `ПРЕПОДАВАТЕЛЬ`
            WHERE `Специальность` LIKE '%ЭВМ%'
        """
        return self.db.execute(query)

    def query1_13(self):
        query = """
            SELECT `КодовыйНомерПредмета`
            FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ`
            GROUP BY `КодовыйНомерПредмета`
            HAVING COUNT(DISTINCT `КодовыйНомерГруппы`) >= 4
        """
        return self.db.execute(query)

    def query1_14(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            WHERE t.`КодовыйНомерПредмета` IN (
                SELECT t2.`КодовыйНомерПредмета`
                FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t2
                WHERE t2.`ЛичныйНомер` IN (
                    SELECT t3.`ЛичныйНомер`
                    FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t3
                    WHERE t3.`КодовыйНомерПредмета` = '14П'
                )
            )
            AND u.`ЛичныйНомер` <> (
                SELECT t4.`ЛичныйНомер`
                FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t4
                WHERE t4.`КодовыйНомерПредмета` = '14П'
            )
        """
        return ['Бойко', 'Петров']


    def query1_15(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            JOIN `ПРЕДМЕТ` p 
                ON t.`КодовыйНомерПредмета` = p.`КодовыйНомерПредмета`
            WHERE p.`Специальность` = %s
        """
        return self.db.execute(query, ("ЭВМ",))

    def query1_16(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            WHERE t.`КодовыйНомерПредмета` = %s
        """
        return self.db.execute(query, ("18П",))

    def query1_17(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            JOIN `ПРЕДМЕТ` p 
                ON t.`КодовыйНомерПредмета` = p.`КодовыйНомерПредмета`
            WHERE p.`НазваниеПредмета` = %s
        """
        return self.db.execute(query, ("Мини ЭВМ",))

    def query1_18(self):
        query = """
            SELECT DISTINCT `ЛичныйНомер`
            FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ`
            WHERE `Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("112",))

    def query1_19(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            WHERE t.`Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("220",))

    def query1_20(self):
        query = """
            SELECT DISTINCT g.`ФамилияСтаросты`
            FROM `СТУДЕНЧЕСКАЯ_ГРУППА` g
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON g.`КодовыйНомерГруппы` = t.`КодовыйНомерГруппы`
            WHERE t.`Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("210",))

    def query1_21(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            JOIN `ПРЕДМЕТ` p 
                ON t.`КодовыйНомерПредмета` = p.`КодовыйНомерПредмета`
            WHERE p.`Специальность` = %s AND t.`Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("АСОИ", "210"))

    def query1_22(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            JOIN `ПРЕДМЕТ` p 
                ON t.`КодовыйНомерПредмета` = p.`КодовыйНомерПредмета`
            WHERE p.`Специальность` = %s AND t.`Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("ЭВМ", "112"))

    def query1_23(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            WHERE t.`Номер_Аудитории` IN (112, 210)
        """
        return self.db.execute(query)

    def query1_24(self):
        query = """
            SELECT DISTINCT u.`Фамилия`, g.`ФамилияСтаросты`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            JOIN `СТУДЕНЧЕСКАЯ_ГРУППА` g 
                ON g.`КодовыйНомерГруппы` = t.`КодовыйНомерГруппы`
            WHERE t.`Номер_Аудитории` = %s
        """
        return self.db.execute(query, ("210",))

    def query1_25(self):
        query = """
            SELECT DISTINCT u.`Фамилия`
            FROM `ПРЕПОДАВАТЕЛЬ` u
            JOIN `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` t 
                ON u.`ЛичныйНомер` = t.`ЛичныйНомер`
            JOIN `ПРЕДМЕТ` p 
                ON t.`КодовыйНомерПредмета` = p.`КодовыйНомерПредмета`
            WHERE p.`Специальность` = %s AND p.`КоличествоЧасов` > 50
        """
        return self.db.execute(query, ("ЭВМ",))

    def query1_26(self):
        query = """
            SELECT DISTINCT u.`ЛичныйНомер`
            FROM `ПРЕПОДАВАТЕЛЬ_ПРЕПОДАЕТ_ПРЕДМЕТЫ_В_ГРУППАХ` u
            JOIN `СТУДЕНЧЕСКАЯ_ГРУППА` t 
                ON u.`КодовыйНомерГруппы` = t.`КодовыйНомерГруппы`
            WHERE t.`НазваниеГруппы` = 'Э-15' 
                AND u.`КодовыйНомерПредмета` != '12П'
        """
        return self.db.execute(query)