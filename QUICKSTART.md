# ⚡ Быстрый старт

## 🚀 Установка

```bash
pip install -r requirements.txt
```

## 📚 Три простых способа использования

### 1️⃣ Демонстрация (самый простой способ)

```bash
python demo.py
```

Показывает примеры всех функций: поиск по названию, жанру и топ фильмов.

---

### 2️⃣ Поиск фильмов

#### По названию:
```bash
python search_by_title.py "Matrix"
```

#### По жанру (из Python):
```python
from main import search_by_genre

search_by_genre('base.db', 'Thriller')
```

---

### 3️⃣ Топ фильмов по году

```bash
# Топ-10 после 2015
python top_movies.py

# Топ-5 после 2010
python top_movies.py 2010 5
```

---

## 🎬 Доступные жанры

Action | Adventure | Animation | Biography | Comedy | Crime | Drama | Fantasy | Horror | Mystery | Romance | Sci-Fi | Thriller | War | Western

---

## 📖 Дальше

- **[USAGE.md](USAGE.md)** - Подробное руководство по всем функциям
- **[EXAMPLES.md](EXAMPLES.md)** - Примеры результатов работы
- **[README.md](README.md)** - Полная документация

---

## 💡 Примеры запросов

### Топ фильмов разных периодов:
```bash
python top_movies.py 2015 10  # 2015+
python top_movies.py 2010 10  # 2010+
python top_movies.py 2000 15  # 2000+
python top_movies.py 1990 20  # 1990+
```

### Поиск по названию:
```bash
python search_by_title.py "Godfather"
python search_by_title.py "Lord of the Rings"
python search_by_title.py "Dark Knight"
```

### Поиск по жанру:
```python
from main import search_by_genre

search_by_genre('base.db', 'Action')    # Экшены
search_by_genre('base.db', 'Comedy')    # Комедии
search_by_genre('base.db', 'Drama')     # Драмы
search_by_genre('base.db', 'Western')   # Вестерны
```

---

## 🛠️ Работа с базой напрямую

```python
from database import Database

with Database('base.db') as db:
    # Все фильмы после 2015 года
    movies = db.select("movies", where="year > ?", params=(2015,))
    
    # Фильмы Нолана
    nolan = db.select("movies", where="director LIKE ?", params=("%Nolan%",))
    
    # Топ-10 по рейтингу
    query = "SELECT * FROM movies ORDER BY imdb_rating DESC LIMIT 10"
    top10 = db.execute(query).fetchall()
```

---

## ✨ Функции

| Функция | Описание | Пример |
|---------|----------|--------|
| `search_movies()` | Поиск по названию | `search_movies('base.db', 'Matrix')` |
| `search_by_genre()` | Поиск по жанру | `search_by_genre('base.db', 'Action')` |
| `get_top_movies_after_year()` | Топ после года | `get_top_movies_after_year('base.db', 2015, 10)` |

---

**Готово! Начните с `python demo.py` чтобы увидеть все возможности! 🎉**

