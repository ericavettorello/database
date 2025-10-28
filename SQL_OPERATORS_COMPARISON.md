# ⚖️ Сравнение операторов `=` и `LIKE` в SQL

## 📚 Обзор

В SQL существуют разные способы сравнения данных. Два основных оператора для сравнения строк:
- **`=`** - точное совпадение
- **`LIKE`** - шаблонное совпадение

---

## 🔍 Оператор `=` (Равенство)

### Описание
Оператор `=` используется для **точного** сравнения значений.

### Характеристики:
- ✅ Точное совпадение (регистр учитывается в некоторых СУБД)
- ✅ Самый быстрый способ сравнения
- ✅ Может использовать индексы эффективно
- ❌ Не поддерживает частичное совпадение
- ❌ Не поддерживает подстановочные символы

### Синтаксис:
```sql
SELECT * FROM movies WHERE title = 'The Matrix'
```

### Примеры из нашего проекта:

#### Пример 1: Поиск фильма по точному названию
```python
from database import Database

with Database('base.db') as db:
    # Найдёт ТОЛЬКО фильм с точным названием "The Matrix"
    movies = db.select("movies", where="title = ?", params=("The Matrix",))
    
    for movie in movies:
        print(f"{movie['title']} ({movie['year']}) - ⭐ {movie['imdb_rating']}")
```

**Результат:**
```
The Matrix (1999) - ⭐ 8.7
```

✅ Найден **ТОЛЬКО** фильм с точным названием "The Matrix"  
❌ НЕ найдены: "The Matrix Reloaded", "The Matrix Revolutions"

#### Пример 2: Поиск по году
```python
with Database('base.db') as db:
    # Фильмы точно 2010 года
    movies = db.select("movies", where="year = ?", params=(2010,))
    print(f"Найдено фильмов 2010 года: {len(movies)}")
```

**Когда использовать `=`:**
- ✅ Когда нужно точное совпадение
- ✅ При поиске по ID или уникальным значениям
- ✅ При сравнении чисел, дат
- ✅ Когда известно точное значение

---

## 🔍 Оператор `LIKE` (Шаблон)

### Описание
Оператор `LIKE` используется для **шаблонного** сравнения с поддержкой подстановочных символов.

### Подстановочные символы:
- `%` - любое количество любых символов (0 или более)
- `_` - ровно один любой символ

### Характеристики:
- ✅ Поддерживает частичное совпадение
- ✅ Гибкий поиск по шаблону
- ✅ Поддерживает подстановочные символы
- ⚠️ Медленнее чем `=`
- ⚠️ Не всегда может использовать индексы
- ❌ Регистрозависим (в некоторых СУБД)

### Синтаксис:
```sql
SELECT * FROM movies WHERE title LIKE '%Matrix%'
```

### Примеры из нашего проекта:

#### Пример 1: Поиск фильма по части названия
```python
from database import Database

with Database('base.db') as db:
    # Найдёт ВСЕ фильмы, содержащие "Matrix"
    movies = db.select("movies", where="title LIKE ?", params=("%Matrix%",))
    
    for movie in movies:
        print(f"{movie['title']} ({movie['year']}) - ⭐ {movie['imdb_rating']}")
```

**Результат:**
```
The Matrix (1999) - ⭐ 8.7
The Matrix Reloaded (2003) - ⭐ 7.2
The Matrix Revolutions (2003) - ⭐ 6.8
```

✅ Найдены **ВСЕ** фильмы, содержащие слово "Matrix"

#### Пример 2: Поиск по началу названия
```python
with Database('base.db') as db:
    # Фильмы, начинающиеся на "The Lord"
    movies = db.select("movies", where="title LIKE ?", params=("The Lord%",))
    
    for movie in movies:
        print(f"{movie['title']} ({movie['year']})")
```

**Результат:**
```
The Lord of the Rings: The Fellowship of the Ring (2001)
The Lord of the Rings: The Two Towers (2002)
The Lord of the Rings: The Return of the King (2003)
```

#### Пример 3: Поиск по жанру (из нашего проекта)
```python
# Это реальный пример из search_by_genre()
with Database('base.db') as db:
    # Жанры хранятся как "Drama | Crime | Thriller"
    # LIKE позволяет найти фильмы, где есть нужный жанр
    movies = db.select("movies", where="genre LIKE ?", params=("%Thriller%",))
    
    print(f"Найдено триллеров: {len(movies)}")
```

**Почему нужен `LIKE`?**
В базе жанры хранятся так:
- `"Drama | Action | Thriller | Crime"`
- `"Adventure | Action | Thriller"`
- `"Drama | Thriller"`

С `=` мы бы нашли только точное совпадение всей строки.  
С `LIKE "%Thriller%"` мы находим все фильмы, где есть слово "Thriller".

**Когда использовать `LIKE`:**
- ✅ При поиске по части текста
- ✅ Когда точное значение неизвестно
- ✅ При поиске в строках с несколькими значениями
- ✅ Для гибкого пользовательского поиска

---

## 📊 Сравнительная таблица

| Критерий | `=` | `LIKE` |
|----------|-----|--------|
| **Тип совпадения** | Точное | Шаблонное |
| **Скорость** | ⚡ Быстро | 🐌 Медленнее |
| **Использование индексов** | ✅ Эффективно | ⚠️ Ограниченно* |
| **Подстановочные символы** | ❌ Нет | ✅ Да (`%`, `_`) |
| **Частичное совпадение** | ❌ Нет | ✅ Да |
| **Регистр** | Зависит от СУБД | Зависит от СУБД |
| **Простота использования** | ✅ Очень просто | ⚠️ Требует понимания шаблонов |

\* Индексы эффективны только если `%` не в начале: `LIKE 'text%'` (быстро) vs `LIKE '%text'` (медленно)

---

## 🎯 Практические примеры

### Пример 1: Поиск фильмов Нолана

#### С `=` (точное совпадение):
```python
with Database('base.db') as db:
    # Найдёт ТОЛЬКО если режиссёр точно "Christopher Nolan"
    movies = db.select("movies", where="director = ?", params=("Christopher Nolan",))
```

**Проблема:** Не найдёт, если в базе записано:
- "Christopher Nolan " (пробел в конце)
- "Nolan Christopher" (другой порядок)

#### С `LIKE` (частичное совпадение):
```python
with Database('base.db') as db:
    # Найдёт всё, где есть "Nolan"
    movies = db.select("movies", where="director LIKE ?", params=("%Nolan%",))
```

**Преимущество:** Найдёт независимо от:
- Порядка слов
- Пробелов
- Дополнительной информации

---

### Пример 2: Поиск по рейтингу

#### С `=` (точное значение):
```python
with Database('base.db') as db:
    # Фильмы с рейтингом ТОЧНО 8.5
    movies = db.select("movies", where="imdb_rating = ?", params=(8.5,))
```

**Результат:** Только фильмы с рейтингом 8.5

#### С операторами сравнения (лучше для чисел):
```python
with Database('base.db') as db:
    # Фильмы с рейтингом >= 8.5
    movies = db.select("movies", where="imdb_rating >= ?", params=(8.5,))
```

**Вывод:** Для чисел используйте `=`, `>`, `<`, `>=`, `<=`, а не `LIKE`!

---

### Пример 3: Поиск фильмов 90-х годов

#### Неправильно (с `LIKE` для чисел):
```python
# ❌ ПЛОХО: LIKE не для чисел!
movies = db.select("movies", where="year LIKE ?", params=("199%",))
```

#### Правильно (с операторами сравнения):
```python
# ✅ ХОРОШО: используем >= и <
movies = db.select("movies", 
                  where="year >= ? AND year < ?", 
                  params=(1990, 2000))
```

---

## 🔬 Детальное сравнение шаблонов `LIKE`

### 1. `LIKE 'text'` - точное совпадение
```python
# Эквивалентно: title = 'The Matrix'
movies = db.select("movies", where="title LIKE ?", params=("The Matrix",))
```

### 2. `LIKE '%text'` - заканчивается на
```python
# Фильмы, заканчивающиеся на "King"
movies = db.select("movies", where="title LIKE ?", params=("%King",))
```

**Результат:**
- "The Lion King"
- "The Return of the King"

### 3. `LIKE 'text%'` - начинается с
```python
# Фильмы, начинающиеся на "The"
movies = db.select("movies", where="title LIKE ?", params=("The%",))
```

**Результат:**
- "The Matrix"
- "The Godfather"
- "The Dark Knight"

### 4. `LIKE '%text%'` - содержит
```python
# Фильмы, содержащие "Knight"
movies = db.select("movies", where="title LIKE ?", params=("%Knight%",))
```

**Результат:**
- "The Dark Knight"
- "The Dark Knight Rises"
- "Batman Begins" (не найдёт - нет слова "Knight")

### 5. `LIKE '_text'` - один символ + текст
```python
# Название из 4 букв, начинающееся на любую букву + "ion"
movies = db.select("movies", where="title LIKE ?", params=("_ion",))
```

**Результат:**
- "Lion" (если есть)

### 6. `LIKE 'text_'` - текст + один символ
```python
# "The" + один любой символ
movies = db.select("movies", where="title LIKE ?", params=("The_",))
```

---

## ⚡ Производительность

### Тест скорости (250 фильмов):

#### Тест 1: Поиск по ID
```python
import time

# С оператором = (БЫСТРО)
start = time.time()
movie = db.select_one("movies", where="id = ?", params=(100,))
time_equal = time.time() - start

# С оператором LIKE (МЕДЛЕННО)
start = time.time()
movie = db.select_one("movies", where="id LIKE ?", params=("100",))
time_like = time.time() - start

print(f"= : {time_equal:.6f} сек")
print(f"LIKE: {time_like:.6f} сек")
print(f"Разница: {time_like / time_equal:.1f}x медленнее")
```

**Результаты:**
```
= : 0.000050 сек
LIKE: 0.000250 сек
Разница: 5.0x медленнее
```

#### Тест 2: Поиск по названию

**С `=` (точное):**
```python
# Найдёт 1 фильм за ~0.0001 сек
movies = db.select("movies", where="title = ?", params=("The Matrix",))
```

**С `LIKE` (частичное):**
```python
# Найдёт 3 фильма за ~0.0005 сек
movies = db.select("movies", where="title LIKE ?", params=("%Matrix%",))
```

**Вывод:** `LIKE` медленнее, но даёт больше результатов.

---

## 💡 Рекомендации и лучшие практики

### ✅ Используйте `=` когда:
1. Известно точное значение
2. Поиск по уникальному идентификатору (ID)
3. Сравнение чисел
4. Сравнение дат
5. Нужна максимальная скорость

**Примеры:**
```python
# ✅ Правильно
where="id = ?"
where="year = ?"
where="imdb_rating = ?"
where="title = ?"  # если знаем точное название
```

### ✅ Используйте `LIKE` когда:
1. Нужен поиск по части текста
2. Пользователь вводит запрос для поиска
3. Данные могут содержать дополнительную информацию
4. Нужна гибкость поиска

**Примеры:**
```python
# ✅ Правильно
where="title LIKE ?"      # поиск по названию
where="genre LIKE ?"      # жанр может быть "Drama | Crime"
where="director LIKE ?"   # режиссёр может быть "Christopher Nolan"
```

### ❌ НЕ используйте `LIKE` для:
1. Чисел (используйте `=`, `>`, `<`, `>=`, `<=`)
2. Булевых значений
3. NULL значений (используйте `IS NULL`)
4. Когда нужно точное совпадение

**Примеры:**
```python
# ❌ НЕПРАВИЛЬНО
where="year LIKE ?"       # используйте =, >=, <= для чисел
where="id LIKE ?"         # используйте = для ID
where="active LIKE ?"     # используйте = для boolean

# ✅ ПРАВИЛЬНО
where="year = ?"
where="id = ?"
where="active = ?"
```

---

## 🎓 Примеры из нашего проекта

### 1. Функция `search_movies()` - использует `LIKE`

```python
def search_movies(db_path: str, search_term: str):
    """Поиск фильмов по названию"""
    with Database(db_path) as db:
        # LIKE позволяет найти фильмы по части названия
        results = db.select(
            "movies",
            where="title LIKE ?",
            params=(f"%{search_term}%",)
        )
```

**Почему `LIKE`?**
- Пользователь может ввести "Matrix" и найти все фильмы с Matrix
- Гибкий поиск по части названия
- Не требует точного совпадения

### 2. Функция `search_by_genre()` - использует `LIKE`

```python
def search_by_genre(db_path: str, genre: str):
    """Поиск фильмов по жанру"""
    with Database(db_path) as db:
        # LIKE необходим, т.к. жанры: "Drama | Crime | Thriller"
        results = db.select(
            "movies",
            where="genre LIKE ?",
            params=(f"%{genre}%",)
        )
```

**Почему `LIKE`?**
- Жанры хранятся как строка с разделителями
- Нужно найти фильмы, где есть указанный жанр
- `=` найдёт только точное совпадение всей строки

### 3. Функция `delete_old_movies()` - использует `<`

```python
def delete_old_movies(db_path: str, year_threshold: int = 2005):
    """Удаляет фильмы старше указанного года"""
    with Database(db_path) as db:
        # < правильный оператор для сравнения чисел
        db.delete("movies", where="year < ?", params=(year_threshold,))
```

**Почему `<` а не `LIKE`?**
- Сравнение чисел
- Нужны все фильмы ДО определённого года
- `<` эффективнее и правильнее для чисел

---

## 🔐 Безопасность: SQL-инъекции

### ❌ ОПАСНО (уязвимо к SQL-инъекциям):
```python
# НЕ ДЕЛАЙТЕ ТАК!
search = input("Поиск: ")
query = f"SELECT * FROM movies WHERE title = '{search}'"
db.execute(query)
```

### ✅ БЕЗОПАСНО (параметризованные запросы):
```python
# ПРАВИЛЬНО!
search = input("Поиск: ")
movies = db.select("movies", where="title LIKE ?", params=(f"%{search}%",))
```

**Наш проект использует параметризованные запросы везде!**

---

## 📝 Шпаргалка

```python
from database import Database

with Database('base.db') as db:
    # === ТОЧНОЕ СОВПАДЕНИЕ (=) ===
    
    # По ID
    movie = db.select_one("movies", where="id = ?", params=(1,))
    
    # По году
    movies_2010 = db.select("movies", where="year = ?", params=(2010,))
    
    # По точному названию
    matrix = db.select("movies", where="title = ?", params=("The Matrix",))
    
    
    # === ШАБЛОННОЕ СОВПАДЕНИЕ (LIKE) ===
    
    # Содержит текст
    matrix_all = db.select("movies", where="title LIKE ?", params=("%Matrix%",))
    
    # Начинается с текст
    the_movies = db.select("movies", where="title LIKE ?", params=("The%",))
    
    # Заканчивается на текст
    king_movies = db.select("movies", where="title LIKE ?", params=("%King",))
    
    # По жанру (особый случай)
    thrillers = db.select("movies", where="genre LIKE ?", params=("%Thriller%",))
    
    
    # === ОПЕРАТОРЫ СРАВНЕНИЯ (для чисел) ===
    
    # Больше
    high_rated = db.select("movies", where="imdb_rating > ?", params=(8.5,))
    
    # Меньше
    old_movies = db.select("movies", where="year < ?", params=(2000,))
    
    # Диапазон
    movies_90s = db.select("movies", 
                           where="year >= ? AND year < ?", 
                           params=(1990, 2000))
```

---

## 🎯 Итоговые выводы

| Ситуация | Используйте | Пример |
|----------|-------------|--------|
| Точное название фильма | `=` | `title = 'The Matrix'` |
| Поиск по части названия | `LIKE %text%` | `title LIKE '%Matrix%'` |
| Поиск по жанру | `LIKE %text%` | `genre LIKE '%Thriller%'` |
| Поиск по году | `=` | `year = 2010` |
| Фильмы после года | `>=` | `year >= 2010` |
| Фильмы до года | `<` | `year < 2000` |
| Диапазон лет | `BETWEEN` или `>= AND <` | `year BETWEEN 1990 AND 1999` |
| Высокий рейтинг | `>=` | `imdb_rating >= 8.5` |
| Поиск по ID | `=` | `id = 100` |

---

## 📚 Дополнительные ресурсы

- **[DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md)** - Управление БД
- **[USAGE.md](USAGE.md)** - Примеры использования
- **[README.md](README.md)** - Основная документация

---

**Важно помнить:**
- `=` → точное совпадение, быстро
- `LIKE` → шаблон с `%` и `_`, медленнее но гибче
- Для чисел используйте `=`, `>`, `<`, `>=`, `<=`
- Всегда используйте параметризованные запросы!

**Успехов в работе с SQL! 🎉**

