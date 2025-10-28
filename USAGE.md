# 🎯 Руководство по использованию

## 📚 Доступные функции

### 1. 🔍 Поиск по названию

#### Через командную строку:
```bash
python search_by_title.py "Matrix"
python search_by_title.py "Dark Knight"
python search_by_title.py "Lord of the Rings"
```

#### Из Python:
```python
from main import search_movies

search_movies('base.db', 'Matrix')
```

**Что выводит:**
- Полная информация о найденных фильмах
- Позиция в топ-250
- Рейтинг IMDB с количеством голосов
- Прямая ссылка на IMDB

---

### 2. 🎭 Поиск по жанру

#### Из Python:
```python
from main import search_by_genre

search_by_genre('base.db', 'Thriller')
search_by_genre('base.db', 'Action')
search_by_genre('base.db', 'Drama')
search_by_genre('base.db', 'Comedy')
search_by_genre('base.db', 'Western')
search_by_genre('base.db', 'Animation')
```

**Что выводит:**
- Список всех фильмов заданного жанра
- Форматированный вывод с использованием `pprint`
- Краткий список названий
- Средний рейтинг найденных фильмов
- Статистика

**Доступные жанры:**
- Action
- Adventure
- Animation
- Biography
- Comedy
- Crime
- Drama
- Family
- Fantasy
- Film-Noir
- History
- Horror
- Music
- Mystery
- Romance
- Sci-Fi
- Sport
- Thriller
- War
- Western

---

### 3. 🏆 Топ фильмов по году

#### Через командную строку:
```bash
# Топ-10 фильмов после 2015 года (по умолчанию)
python top_movies.py

# Топ-10 фильмов после 2010 года
python top_movies.py 2010

# Топ-5 фильмов после 2010 года
python top_movies.py 2010 5

# Топ-20 фильмов после 2015 года
python top_movies.py 2015 20

# Топ-10 фильмов после 2000 года
python top_movies.py 2000

# Топ-15 фильмов после 1990 года
python top_movies.py 1990 15
```

#### Из Python:
```python
from main import get_top_movies_after_year

# Топ-10 фильмов после 2015 года
get_top_movies_after_year('base.db', 2015, 10)

# Топ-5 фильмов после 2010 года
get_top_movies_after_year('base.db', 2010, 5)

# Топ-20 фильмов после 2000 года
get_top_movies_after_year('base.db', 2000, 20)
```

**Что выводит:**
- Красивую ASCII-таблицу с результатами
- Детальную информацию о каждом фильме
- Статистику (всего фильмов, средний рейтинг, лучший фильм)
- Информацию о режиссёре, жанре, длительности

---

## 🎬 Демонстрация

Запустите полную демонстрацию всех функций:

```bash
python demo.py
```

Этот скрипт последовательно продемонстрирует:
1. Поиск по названию (Matrix, Lord of the Rings, Godfather)
2. Поиск по жанру (Western, Animation)
3. Топ фильмов (топ-5 после 2015, топ-3 после 2010)

---

## 💾 Работа с базой данных напрямую

### Импорт модуля Database:
```python
from database import Database

# Контекстный менеджер (рекомендуется)
with Database('base.db') as db:
    # Ваш код здесь
    movies = db.select("movies", where="year > ?", params=(2015,))
```

### Примеры запросов:

#### Все фильмы определённого режиссёра:
```python
with Database('base.db') as db:
    nolan_films = db.select(
        "movies",
        where="director LIKE ?",
        params=("%Nolan%",)
    )
    for film in nolan_films:
        print(f"{film['title']} ({film['year']}) - ⭐ {film['imdb_rating']}")
```

#### Топ-10 фильмов по рейтингу:
```python
with Database('base.db') as db:
    query = """
        SELECT title, year, imdb_rating, director
        FROM movies
        ORDER BY imdb_rating DESC
        LIMIT 10
    """
    top_movies = db.execute(query).fetchall()
    for i, movie in enumerate(top_movies, 1):
        print(f"{i}. {movie['title']} - ⭐ {movie['imdb_rating']}")
```

#### Фильмы по десятилетиям:
```python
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

#### Поиск по нескольким критериям:
```python
with Database('base.db') as db:
    # Триллеры Нолана
    query = """
        SELECT * FROM movies
        WHERE director LIKE ? AND genre LIKE ?
        ORDER BY imdb_rating DESC
    """
    results = db.execute(query, ("%Nolan%", "%Thriller%")).fetchall()
```

---

## 📊 Статистические запросы

### Средний рейтинг по жанрам:
```python
with Database('base.db') as db:
    query = """
        SELECT 
            genre,
            COUNT(*) as count,
            AVG(imdb_rating) as avg_rating,
            MAX(imdb_rating) as max_rating
        FROM movies
        GROUP BY genre
        ORDER BY avg_rating DESC
        LIMIT 10
    """
    stats = db.execute(query).fetchall()
```

### Самые продуктивные режиссёры:
```python
with Database('base.db') as db:
    query = """
        SELECT 
            director,
            COUNT(*) as film_count,
            AVG(imdb_rating) as avg_rating
        FROM movies
        GROUP BY director
        HAVING film_count > 1
        ORDER BY film_count DESC, avg_rating DESC
        LIMIT 10
    """
    directors = db.execute(query).fetchall()
```

### Динамика по годам:
```python
with Database('base.db') as db:
    query = """
        SELECT 
            year,
            COUNT(*) as count,
            AVG(imdb_rating) as avg_rating
        FROM movies
        GROUP BY year
        ORDER BY year DESC
    """
    yearly_stats = db.execute(query).fetchall()
```

---

## 🛠️ Полезные советы

### 1. Интерактивный режим поиска:
```bash
# Запустить без параметров для интерактивного режима
python search_by_title.py
```

### 2. Комбинирование функций:
```python
from main import search_by_genre, get_top_movies_after_year

# Сначала получаем топ современных фильмов
recent_top = get_top_movies_after_year('base.db', 2015, 10)

# Затем ищем все экшены
action_movies = search_by_genre('base.db', 'Action')
```

### 3. Экспорт результатов:
```python
from main import search_by_genre
import json

# Получаем результаты
movies = search_by_genre('base.db', 'Thriller')

# Сохраняем в JSON
with open('thriller_movies.json', 'w', encoding='utf-8') as f:
    json.dump(movies, f, ensure_ascii=False, indent=2)
```

### 4. Фильтрация результатов:
```python
from main import search_by_genre

# Получаем все драмы
dramas = search_by_genre('base.db', 'Drama')

# Фильтруем только с рейтингом > 8.5
top_dramas = [m for m in dramas if m['Рейтинг'] > 8.5]
print(f"Найдено драм с рейтингом > 8.5: {len(top_dramas)}")
```

---

## 🎨 Кастомные запросы

### Создание собственных функций поиска:

```python
from database import Database

def search_by_decade(db_path: str, decade: int):
    """
    Поиск фильмов по десятилетию
    
    Args:
        db_path: Путь к базе данных
        decade: Десятилетие (например, 1990, 2000, 2010)
    """
    with Database(db_path) as db:
        query = """
            SELECT * FROM movies
            WHERE year >= ? AND year < ?
            ORDER BY imdb_rating DESC
        """
        results = db.execute(query, (decade, decade + 10)).fetchall()
        
        print(f"\n🎬 Фильмы {decade}-х годов:")
        for movie in results:
            print(f"  {movie['title']} ({movie['year']}) - ⭐ {movie['imdb_rating']}")
        
        return results

# Использование
search_by_decade('base.db', 1990)
```

```python
def search_by_duration(db_path: str, min_duration: int, max_duration: int):
    """
    Поиск фильмов по длительности
    
    Args:
        db_path: Путь к базе данных
        min_duration: Минимальная длительность в минутах
        max_duration: Максимальная длительность в минутах
    """
    with Database(db_path) as db:
        # Парсим длительность из формата "Xh Ymin"
        query = """
            SELECT *, 
                   CAST(SUBSTR(duration, 1, INSTR(duration, 'h')-1) AS INTEGER) * 60 +
                   CAST(SUBSTR(duration, INSTR(duration, 'h')+2, INSTR(duration, 'min')-INSTR(duration, 'h')-2) AS INTEGER) as total_minutes
            FROM movies
            WHERE total_minutes BETWEEN ? AND ?
            ORDER BY imdb_rating DESC
        """
        results = db.execute(query, (min_duration, max_duration)).fetchall()
        
        print(f"\n⏱️  Фильмы длительностью {min_duration}-{max_duration} минут:")
        for movie in results:
            print(f"  {movie['title']} - {movie['duration']} - ⭐ {movie['imdb_rating']}")
        
        return results

# Использование: фильмы длительностью 2-2.5 часа
search_by_duration('base.db', 120, 150)
```

---

## 📝 Примечания

- Все функции поддерживают русский язык в выводе
- Используется логирование всех операций с БД
- Все запросы защищены от SQL-инъекций (параметризованные запросы)
- База данных открывается через контекстный менеджер для автоматического закрытия соединения

---

**Больше примеров см. в [EXAMPLES.md](EXAMPLES.md)**

