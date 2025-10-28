"""
Модуль для работы с базой данных SQLite3.

Предоставляет класс Database для упрощенной работы с SQLite3,
включая все основные операции CRUD и вспомогательные методы.
"""

import sqlite3
import logging
from typing import Any, List, Tuple, Optional, Union
from contextlib import contextmanager


# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Database:
    """
    Класс для работы с базой данных SQLite3.
    
    Поддерживает контекстные менеджеры для автоматического управления соединением.
    Все методы имеют встроенное логирование и обработку ошибок.
    
    Примеры использования:
        # Способ 1: С контекстным менеджером
        with Database('base.db') as db:
            db.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
            db.insert("users", {"name": "Иван"})
        
        # Способ 2: Ручное управление соединением
        db = Database('base.db')
        db.connect()
        db.insert("users", {"name": "Петр"})
        db.disconnect()
    """
    
    def __init__(self, db_name: str = 'base.db'):
        """
        Инициализация объекта базы данных.
        
        Args:
            db_name: Имя файла базы данных (по умолчанию 'base.db')
        """
        self.db_name = db_name
        self.connection: Optional[sqlite3.Connection] = None
        self.cursor: Optional[sqlite3.Cursor] = None
        logger.info(f"Инициализирован объект Database для файла: {db_name}")
    
    def __enter__(self):
        """
        Вход в контекстный менеджер.
        
        Returns:
            Database: Текущий объект базы данных
        """
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Выход из контекстного менеджера.
        
        Args:
            exc_type: Тип исключения (если было)
            exc_val: Значение исключения
            exc_tb: Traceback исключения
        """
        if exc_type is not None:
            logger.error(f"Ошибка в контекстном менеджере: {exc_val}")
            self.rollback()
        self.disconnect()
    
    def connect(self) -> None:
        """
        Устанавливает соединение с базой данных.
        
        Raises:
            sqlite3.Error: При ошибке подключения к базе данных
        """
        try:
            self.connection = sqlite3.connect(self.db_name)
            self.connection.row_factory = sqlite3.Row  # Для доступа к колонкам по имени
            self.cursor = self.connection.cursor()
            logger.info(f"Успешное подключение к базе данных: {self.db_name}")
        except sqlite3.Error as e:
            logger.error(f"Ошибка подключения к базе данных: {e}")
            raise
    
    def disconnect(self) -> None:
        """
        Закрывает соединение с базой данных.
        """
        try:
            if self.connection:
                self.connection.commit()
                self.connection.close()
                logger.info(f"Соединение с базой данных {self.db_name} закрыто")
                self.connection = None
                self.cursor = None
        except sqlite3.Error as e:
            logger.error(f"Ошибка при закрытии соединения: {e}")
    
    def commit(self) -> None:
        """
        Фиксирует текущую транзакцию.
        
        Raises:
            sqlite3.Error: При ошибке фиксации транзакции
        """
        try:
            if self.connection:
                self.connection.commit()
                logger.info("Транзакция успешно зафиксирована")
        except sqlite3.Error as e:
            logger.error(f"Ошибка при фиксации транзакции: {e}")
            raise
    
    def rollback(self) -> None:
        """
        Откатывает текущую транзакцию.
        """
        try:
            if self.connection:
                self.connection.rollback()
                logger.info("Транзакция откатана")
        except sqlite3.Error as e:
            logger.error(f"Ошибка при откате транзакции: {e}")
    
    def execute(self, query: str, params: Union[Tuple, List] = ()) -> sqlite3.Cursor:
        """
        Выполняет SQL-запрос.
        
        Args:
            query: SQL-запрос для выполнения
            params: Параметры для подстановки в запрос (по умолчанию пустой кортеж)
        
        Returns:
            sqlite3.Cursor: Курсор с результатами выполнения запроса
        
        Raises:
            sqlite3.Error: При ошибке выполнения запроса
        """
        try:
            logger.info(f"Выполнение запроса: {query[:100]}...")
            self.cursor.execute(query, params)
            self.connection.commit()
            logger.info("Запрос успешно выполнен")
            return self.cursor
        except sqlite3.Error as e:
            logger.error(f"Ошибка выполнения запроса: {e}")
            self.rollback()
            raise
    
    def execute_many(self, query: str, params_list: List[Union[Tuple, List]]) -> None:
        """
        Выполняет SQL-запрос для множественных данных.
        
        Args:
            query: SQL-запрос для выполнения
            params_list: Список кортежей/списков с параметрами
        
        Raises:
            sqlite3.Error: При ошибке выполнения запроса
        """
        try:
            logger.info(f"Выполнение множественного запроса для {len(params_list)} записей")
            self.cursor.executemany(query, params_list)
            self.connection.commit()
            logger.info(f"Успешно обработано {len(params_list)} записей")
        except sqlite3.Error as e:
            logger.error(f"Ошибка выполнения множественного запроса: {e}")
            self.rollback()
            raise
    
    def create_table(self, table_name: str, columns: str) -> None:
        """
        Создает таблицу в базе данных.
        
        Args:
            table_name: Имя создаваемой таблицы
            columns: Описание колонок (например: "id INTEGER PRIMARY KEY, name TEXT")
        
        Example:
            db.create_table("users", "id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, age INTEGER")
        """
        query = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns})"
        logger.info(f"Создание таблицы: {table_name}")
        self.execute(query)
        logger.info(f"Таблица {table_name} успешно создана")
    
    def drop_table(self, table_name: str) -> None:
        """
        Удаляет таблицу из базы данных.
        
        Args:
            table_name: Имя таблицы для удаления
        """
        query = f"DROP TABLE IF EXISTS {table_name}"
        logger.info(f"Удаление таблицы: {table_name}")
        self.execute(query)
        logger.info(f"Таблица {table_name} успешно удалена")
    
    def table_exists(self, table_name: str) -> bool:
        """
        Проверяет существование таблицы в базе данных.
        
        Args:
            table_name: Имя таблицы для проверки
        
        Returns:
            bool: True если таблица существует, иначе False
        """
        query = "SELECT name FROM sqlite_master WHERE type='table' AND name=?"
        logger.info(f"Проверка существования таблицы: {table_name}")
        result = self.execute(query, (table_name,)).fetchone()
        exists = result is not None
        logger.info(f"Таблица {table_name} {'существует' if exists else 'не существует'}")
        return exists
    
    def get_tables(self) -> List[str]:
        """
        Получает список всех таблиц в базе данных.
        
        Returns:
            List[str]: Список имен таблиц
        """
        query = "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        logger.info("Получение списка всех таблиц")
        results = self.execute(query).fetchall()
        tables = [row[0] for row in results]
        logger.info(f"Найдено таблиц: {len(tables)}")
        return tables
    
    def insert(self, table_name: str, data: dict) -> int:
        """
        Вставляет одну запись в таблицу.
        
        Args:
            table_name: Имя таблицы
            data: Словарь с данными для вставки (ключ = имя колонки, значение = данные)
        
        Returns:
            int: ID последней вставленной записи
        
        Example:
            last_id = db.insert("users", {"name": "Иван", "age": 30})
        """
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['?' for _ in data])
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        logger.info(f"Вставка записи в таблицу {table_name}")
        self.execute(query, tuple(data.values()))
        last_id = self.cursor.lastrowid
        logger.info(f"Запись успешно вставлена с ID: {last_id}")
        return last_id
    
    def insert_many(self, table_name: str, data_list: List[dict]) -> None:
        """
        Вставляет несколько записей в таблицу.
        
        Args:
            table_name: Имя таблицы
            data_list: Список словарей с данными для вставки
        
        Example:
            db.insert_many("users", [
                {"name": "Иван", "age": 30},
                {"name": "Мария", "age": 25}
            ])
        """
        if not data_list:
            logger.warning("Передан пустой список для вставки")
            return
        
        columns = ', '.join(data_list[0].keys())
        placeholders = ', '.join(['?' for _ in data_list[0]])
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        
        params_list = [tuple(d.values()) for d in data_list]
        logger.info(f"Множественная вставка {len(data_list)} записей в таблицу {table_name}")
        self.execute_many(query, params_list)
        logger.info(f"Успешно вставлено {len(data_list)} записей")
    
    def select(self, table_name: str, columns: str = '*', 
               where: str = '', params: Tuple = ()) -> List[sqlite3.Row]:
        """
        Выбирает записи из таблицы.
        
        Args:
            table_name: Имя таблицы
            columns: Колонки для выборки (по умолчанию все - '*')
            where: Условие WHERE (без ключевого слова WHERE)
            params: Параметры для условия WHERE
        
        Returns:
            List[sqlite3.Row]: Список записей (можно обращаться по индексу или имени колонки)
        
        Example:
            # Все записи
            users = db.select("users")
            
            # С условием
            users = db.select("users", columns="name, age", where="age > ?", params=(18,))
        """
        query = f"SELECT {columns} FROM {table_name}"
        if where:
            query += f" WHERE {where}"
        
        logger.info(f"Выборка из таблицы {table_name}")
        results = self.execute(query, params).fetchall()
        logger.info(f"Найдено записей: {len(results)}")
        return results
    
    def select_one(self, table_name: str, columns: str = '*',
                   where: str = '', params: Tuple = ()) -> Optional[sqlite3.Row]:
        """
        Выбирает одну запись из таблицы.
        
        Args:
            table_name: Имя таблицы
            columns: Колонки для выборки (по умолчанию все - '*')
            where: Условие WHERE (без ключевого слова WHERE)
            params: Параметры для условия WHERE
        
        Returns:
            Optional[sqlite3.Row]: Первая найденная запись или None
        
        Example:
            user = db.select_one("users", where="id = ?", params=(1,))
            if user:
                print(user['name'])
        """
        query = f"SELECT {columns} FROM {table_name}"
        if where:
            query += f" WHERE {where}"
        query += " LIMIT 1"
        
        logger.info(f"Выборка одной записи из таблицы {table_name}")
        result = self.execute(query, params).fetchone()
        logger.info(f"Запись {'найдена' if result else 'не найдена'}")
        return result
    
    def update(self, table_name: str, data: dict, where: str, params: Tuple = ()) -> int:
        """
        Обновляет записи в таблице.
        
        Args:
            table_name: Имя таблицы
            data: Словарь с данными для обновления
            where: Условие WHERE (без ключевого слова WHERE)
            params: Параметры для условия WHERE
        
        Returns:
            int: Количество обновленных записей
        
        Example:
            updated = db.update("users", {"age": 31}, where="name = ?", params=("Иван",))
            print(f"Обновлено записей: {updated}")
        """
        set_clause = ', '.join([f"{key} = ?" for key in data.keys()])
        query = f"UPDATE {table_name} SET {set_clause} WHERE {where}"
        
        # Объединяем параметры: сначала значения для SET, потом для WHERE
        all_params = tuple(data.values()) + params
        
        logger.info(f"Обновление записей в таблице {table_name}")
        self.execute(query, all_params)
        updated_count = self.cursor.rowcount
        logger.info(f"Обновлено записей: {updated_count}")
        return updated_count
    
    def delete(self, table_name: str, where: str = '', params: Tuple = ()) -> int:
        """
        Удаляет записи из таблицы.
        
        Args:
            table_name: Имя таблицы
            where: Условие WHERE (без ключевого слова WHERE). Если не указано, удалит ВСЕ записи!
            params: Параметры для условия WHERE
        
        Returns:
            int: Количество удаленных записей
        
        Example:
            deleted = db.delete("users", where="age < ?", params=(18,))
            print(f"Удалено записей: {deleted}")
        """
        query = f"DELETE FROM {table_name}"
        if where:
            query += f" WHERE {where}"
        else:
            logger.warning(f"ВНИМАНИЕ: Удаление ВСЕХ записей из таблицы {table_name}")
        
        logger.info(f"Удаление записей из таблицы {table_name}")
        self.execute(query, params)
        deleted_count = self.cursor.rowcount
        logger.info(f"Удалено записей: {deleted_count}")
        return deleted_count
    
    def count(self, table_name: str, where: str = '', params: Tuple = ()) -> int:
        """
        Подсчитывает количество записей в таблице.
        
        Args:
            table_name: Имя таблицы
            where: Условие WHERE (без ключевого слова WHERE)
            params: Параметры для условия WHERE
        
        Returns:
            int: Количество записей
        
        Example:
            total = db.count("users")
            adults = db.count("users", where="age >= ?", params=(18,))
        """
        query = f"SELECT COUNT(*) FROM {table_name}"
        if where:
            query += f" WHERE {where}"
        
        logger.info(f"Подсчет записей в таблице {table_name}")
        result = self.execute(query, params).fetchone()
        count = result[0]
        logger.info(f"Количество записей: {count}")
        return count
    
    def get_table_info(self, table_name: str) -> List[Tuple]:
        """
        Получает информацию о структуре таблицы.
        
        Args:
            table_name: Имя таблицы
        
        Returns:
            List[Tuple]: Список кортежей с информацией о колонках
                        (id, name, type, notnull, default_value, pk)
        
        Example:
            info = db.get_table_info("users")
            for col in info:
                print(f"Колонка: {col[1]}, Тип: {col[2]}")
        """
        query = f"PRAGMA table_info({table_name})"
        logger.info(f"Получение информации о таблице {table_name}")
        results = self.execute(query).fetchall()
        logger.info(f"Найдено колонок: {len(results)}")
        return results
    
    @contextmanager
    def transaction(self):
        """
        Контекстный менеджер для управления транзакциями.
        
        При успешном выполнении блока автоматически фиксирует транзакцию.
        При ошибке откатывает изменения.
        
        Example:
            with db.transaction():
                db.insert("users", {"name": "Иван"})
                db.insert("orders", {"user_id": 1, "amount": 100})
                # Если здесь возникнет ошибка, оба INSERT будут отменены
        """
        logger.info("Начало транзакции")
        try:
            yield
            self.commit()
            logger.info("Транзакция успешно завершена")
        except Exception as e:
            logger.error(f"Ошибка в транзакции: {e}")
            self.rollback()
            raise
    
    def vacuum(self) -> None:
        """
        Выполняет VACUUM для оптимизации базы данных.
        
        Очищает неиспользуемое пространство и дефрагментирует базу данных.
        """
        logger.info("Выполнение VACUUM для оптимизации базы данных")
        try:
            self.cursor.execute("VACUUM")
            logger.info("VACUUM успешно выполнен")
        except sqlite3.Error as e:
            logger.error(f"Ошибка выполнения VACUUM: {e}")
            raise
    
    def get_db_size(self) -> int:
        """
        Получает размер базы данных в байтах.
        
        Returns:
            int: Размер файла базы данных в байтах
        """
        import os
        if os.path.exists(self.db_name):
            size = os.path.getsize(self.db_name)
            logger.info(f"Размер базы данных: {size} байт ({size / 1024:.2f} КБ)")
            return size
        else:
            logger.warning(f"Файл базы данных {self.db_name} не найден")
            return 0


if __name__ == "__main__":
    # Пример использования
    print("=== Демонстрация работы модуля Database ===\n")
    
    # Использование с контекстным менеджером
    with Database('example.db') as db:
        # Создание таблицы
        db.create_table("users", 
                       "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                       "name TEXT NOT NULL, "
                       "age INTEGER, "
                       "email TEXT")
        
        # Вставка данных
        user_id = db.insert("users", {
            "name": "Иван Иванов",
            "age": 30,
            "email": "ivan@example.com"
        })
        print(f"Вставлен пользователь с ID: {user_id}")
        
        # Множественная вставка
        db.insert_many("users", [
            {"name": "Мария Петрова", "age": 25, "email": "maria@example.com"},
            {"name": "Петр Сидоров", "age": 35, "email": "petr@example.com"}
        ])
        
        # Выборка всех пользователей
        print("\n--- Все пользователи ---")
        users = db.select("users")
        for user in users:
            print(f"ID: {user['id']}, Имя: {user['name']}, Возраст: {user['age']}")
        
        # Выборка с условием
        print("\n--- Пользователи старше 28 лет ---")
        adults = db.select("users", where="age > ?", params=(28,))
        for user in adults:
            print(f"Имя: {user['name']}, Возраст: {user['age']}")
        
        # Обновление
        db.update("users", {"age": 31}, where="name = ?", params=("Иван Иванов",))
        print("\n--- После обновления возраста Ивана ---")
        user = db.select_one("users", where="name = ?", params=("Иван Иванов",))
        print(f"Имя: {user['name']}, Новый возраст: {user['age']}")
        
        # Подсчет
        total = db.count("users")
        print(f"\nВсего пользователей в базе: {total}")
        
        # Информация о таблице
        print("\n--- Структура таблицы users ---")
        table_info = db.get_table_info("users")
        for col in table_info:
            print(f"Колонка: {col[1]}, Тип: {col[2]}, NOT NULL: {col[3]}, PK: {col[5]}")
        
        # Список всех таблиц
        print("\n--- Все таблицы в базе ---")
        tables = db.get_tables()
        for table in tables:
            print(f"- {table}")
        
        # Удаление записи
        deleted = db.delete("users", where="age < ?", params=(26,))
        print(f"\nУдалено пользователей младше 26 лет: {deleted}")
        
        # Размер базы данных
        print(f"\nРазмер базы данных: {db.get_db_size()} байт")
    
    print("\n=== Демонстрация завершена ===")

