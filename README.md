# 🎬 Search - Поиск фильмов IMDB Top 250

Проект для работы с базой данных фильмов из топ-250 IMDB с использованием SQLite3.

> 🗂️ **[Навигация по документации →](INDEX.md)**

## 📁 Структура проекта

```
Search/
├── database.py          # Модуль для работы с SQLite3
├── main.py              # Основной модуль с функциями импорта и поиска
├── search_by_title.py   # Скрипт поиска фильмов по названию
├── top_movies.py        # Скрипт вывода топ фильмов по году
├── demo.py              # Демонстрация всех функций
├── manage_database.py   # Интерактивное управление БД
├── cleanup_database.py  # Автоматическая очистка и оптимизация
├── base.db              # База данных SQLite
├── imdb_top_250.csv     # Исходные данные CSV
├── requirements.txt     # Зависимости проекта
├── README.md            # 📖 Основная документация
├── USAGE.md             # 🎯 Подробное руководство по использованию
└── EXAMPLES.md          # 📋 Примеры результатов работы
```

## 🚀 Установка

```bash
pip install -r requirements.txt
```

## 📊 База данных

База данных содержит **250 фильмов** из топ-250 IMDB со следующими полями:
- Позиция в рейтинге
- Название
- Год выпуска
- Жанр
- Длительность
- Страна производства
- Режиссёр
- Рейтинг IMDB
- Количество голосов
- Ссылка на IMDB

## 🔍 Поиск фильмов

### 1. Поиск по названию

**Через командную строку:**
```bash
python search_by_title.py "Dark Knight"
python search_by_title.py "Lord of the Rings"
python search_by_title.py "Godfather"
```

**Интерактивный режим:**
```bash
python search_by_title.py
```
Затем вводите поисковые запросы. Для выхода введите `exit`.

**Из Python кода:**
```python
from main import search_movies

search_movies('base.db', 'Matrix')
```

### 2. Поиск по жанру

**Из Python кода:**
```python
from main import search_by_genre

# Поиск всех триллеров
search_by_genre('base.db', 'Thriller')

# Другие примеры
search_by_genre('base.db', 'Action')
search_by_genre('base.db', 'Drama')
search_by_genre('base.db', 'Comedy')
search_by_genre('base.db', 'Western')
```

Функция выводит:
- Полную информацию о каждом фильме (с использованием `pprint`)
- Краткий список названий
- Средний рейтинг найденных фильмов

### 3. Топ фильмов по году

**Через командную строку:**
```bash
# Топ-10 фильмов после 2015 года (по умолчанию)
python top_movies.py

# Топ-10 фильмов после 2010 года
python top_movies.py 2010

# Топ-5 фильмов после 2010 года
python top_movies.py 2010 5

# Топ-20 фильмов после 2015 года
python top_movies.py 2015 20
```

**Из Python кода:**
```python
from main import get_top_movies_after_year

# Топ-10 фильмов после 2015 года
get_top_movies_after_year('base.db', 2015, 10)

# Топ-5 фильмов после 2010 года
get_top_movies_after_year('base.db', 2010, 5)
```

Функция выводит:
- Красивую таблицу с результатами
- Детальную информацию о каждом фильме
- Статистику (всего фильмов, средний рейтинг, лучший фильм)

### 4. Управление базой данных

**Автоматическая очистка и оптимизация:**
```bash
# Удалить фильмы до 2005 года + оптимизировать (с резервной копией)
python cleanup_database.py

# Восстановить из резервной копии
python cleanup_database.py restore

# Создать резервную копию
python cleanup_database.py backup
```

**Интерактивное меню:**
```bash
python manage_database.py
```

Доступные операции:
- 💾 Создание резервных копий
- 🗑️ Удаление старых фильмов
- 🔧 Оптимизация базы (VACUUM)
- ♻️ Восстановление из резервных копий
- 📊 Статистика базы данных

> 📖 **Подробное руководство: [DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md)**

## 📥 Импорт данных

Для импорта данных из CSV в базу данных:

```python
from main import import_csv_to_db

import_csv_to_db('imdb_top_250.csv', 'base.db')
```

При повторном импорте старые данные автоматически удаляются.

## 🛠️ Модуль database.py

Класс `Database` предоставляет все необходимые методы для работы с SQLite3:

### Основные методы:

```python
from database import Database

# Использование с контекстным менеджером
with Database('base.db') as db:
    # Создание таблицы
    db.create_table("users", "id INTEGER PRIMARY KEY, name TEXT")
    
    # Вставка данных
    db.insert("users", {"name": "Иван"})
    
    # Чтение данных
    users = db.select("users")
    
    # Обновление данных
    db.update("users", {"name": "Петр"}, where="id = ?", params=(1,))
    
    # Удаление данных
    db.delete("users", where="id = ?", params=(1,))
    
    # Подсчёт записей
    count = db.count("users")
```

### Все доступные методы:

#### Управление соединением:
- `connect()` - подключение к БД
- `disconnect()` - отключение от БД

#### Операции с таблицами:
- `create_table(table_name, columns)` - создание таблицы
- `drop_table(table_name)` - удаление таблицы
- `table_exists(table_name)` - проверка существования
- `get_tables()` - список всех таблиц
- `get_table_info(table_name)` - структура таблицы

#### CRUD операции:
- `insert(table_name, data)` - вставка записи
- `insert_many(table_name, data_list)` - множественная вставка
- `select(table_name, columns, where, params)` - выборка записей
- `select_one(table_name, columns, where, params)` - выборка одной записи
- `update(table_name, data, where, params)` - обновление записей
- `delete(table_name, where, params)` - удаление записей
- `count(table_name, where, params)` - подсчёт записей

#### Транзакции:
- `commit()` - фиксация изменений
- `rollback()` - откат изменений
- `transaction()` - контекстный менеджер для транзакций

#### Утилиты:
- `execute(query, params)` - выполнение SQL запроса
- `execute_many(query, params_list)` - множественное выполнение
- `vacuum()` - оптимизация БД
- `get_db_size()` - размер БД в байтах

## 📝 Примеры использования

### Поиск фильмов определённого режиссёра:

```python
from database import Database

with Database('base.db') as db:
    nolan_films = db.select(
        "movies",
        where="director LIKE ?",
        params=("%Nolan%",)
    )
    
    for film in nolan_films:
        print(f"{film['title']} ({film['year']}) - ⭐ {film['imdb_rating']}")
```

### Топ-10 фильмов по рейтингу:

```python
from database import Database

with Database('base.db') as db:
    query = """
        SELECT title, year, imdb_rating, director
        FROM movies
        ORDER BY imdb_rating DESC
        LIMIT 10
    """
    top_movies = db.execute(query).fetchall()
    
    for i, movie in enumerate(top_movies, 1):
        print(f"{i}. {movie['title']} ({movie['year']}) - ⭐ {movie['imdb_rating']}")
```

### Статистика по годам:

```python
from database import Database

with Database('base.db') as db:
    query = """
        SELECT 
            (year / 10) * 10 as decade,
            COUNT(*) as count,
            AVG(imdb_rating) as avg_rating
        FROM movies
        GROUP BY decade
        ORDER BY decade DESC
    """
    stats = db.execute(query).fetchall()
    
    for stat in stats:
        print(f"{stat['decade']}s: {stat['count']} фильмов, "
              f"средний рейтинг: {stat['avg_rating']:.2f}")
```

## 🎯 Быстрый старт

### Запуск демонстрации всех функций:

```bash
python demo.py
```

Этот скрипт продемонстрирует:
- 🔍 Поиск фильмов по названию
- 🎭 Поиск фильмов по жанру
- 🏆 Топ фильмов по году

### Примеры использования:

```bash
# Поиск фильма по названию
python search_by_title.py "Dark Knight"

# Топ-10 фильмов после 2015 года
python top_movies.py

# Топ-5 фильмов после 2010 года
python top_movies.py 2010 5
```

> 📋 **Подробные примеры результатов работы смотрите в [EXAMPLES.md](EXAMPLES.md)**  
> 🎯 **Полное руководство по использованию смотрите в [USAGE.md](USAGE.md)**

## ✨ Особенности

- ✅ Русские докстринги во всех функциях
- ✅ Логирование всех операций
- ✅ Контекстные менеджеры для автоматического управления соединениями
- ✅ Обработка ошибок и откат транзакций
- ✅ Типизация (type hints)
- ✅ Поддержка параметризованных запросов (защита от SQL-инъекций)
- ✅ Красивый вывод результатов с использованием `pprint`

> ⚖️ **Хотите понять разницу между `=` и `LIKE` в SQL?**  
> Читайте: **[SQL_OPERATORS_COMPARISON.md](SQL_OPERATORS_COMPARISON.md)**

## 📄 Лицензия

Учебный проект для изучения работы с SQLite3 и Python.

---

**Автор:** ZeroCoding  
**Модуль:** 3  
**Тема:** Работа с базами данных SQLite3

