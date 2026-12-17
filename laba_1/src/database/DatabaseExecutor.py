from .DatabaseConnection import database_connection


class DatabaseExecuter:
    def __init__(self):
        self.connection = database_connection.get_connection()

    def execute(self, query, params=None):
        cursor = self.connection.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            if not query.strip().upper().startswith("SELECT"):
                self.connection.commit()
            else:
                return cursor.fetchall()

        except Exception as e:
            self.connection.rollback()
            print(f"Ошибка SQL: {e}")
        finally:
            cursor.close()


database_executer = DatabaseExecuter()