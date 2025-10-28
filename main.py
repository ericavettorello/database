"""
Скрипт для импорта данных из CSV файла в базу данных SQLite
Использует модуль database.py для работы с БД
"""
import os
import csv
from pprint import pprint
from dotenv import load_dotenv
from database import Database


def import_csv_to_db(csv_file: str, db_path: str):
    """
    Импортирует данные из CSV файла в базу данных.
    
    Args:
        csv_file: Путь к CSV файлу
        db_path: Путь к файлу базы данных
    """
    print("=" * 80)
    print("ИМПОРТ ДАННЫХ ИЗ CSV В БАЗУ ДАННЫХ")
    print("=" * 80)
    
    # Проверяем существование CSV файла
    if not os.path.exists(csv_file):
        print(f"❌ Ошибка: Файл {csv_file} не найден!")
        return
    
    print(f"\n📂 CSV файл: {csv_file}")
    print(f"📂 База данных: {db_path}\n")
    
    # Подключаемся к базе данных
    with Database(db_path) as db:
        # Создаём таблицу для фильмов
        print("📝 Создание таблицы 'movies'...")
        db.create_table(
            "movies",
            """
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rank_position INTEGER,
            title TEXT NOT NULL,
            year INTEGER,
            genre TEXT,
            duration TEXT,
            origin TEXT,
            director TEXT,
            imdb_rating REAL,
            rating_count INTEGER,
            imdb_link TEXT
            """
        )
        print("✅ Таблица 'movies' создана успешно\n")
        
        # Проверяем, есть ли уже данные в таблице
        existing_count = db.count("movies")
        if existing_count > 0:
            print(f"⚠️  В таблице уже есть {existing_count} записей!")
            print("🗑️  Очистка таблицы перед импортом...")
            db.execute("DELETE FROM movies")
            print("✅ Таблица очищена\n")
        
        # Читаем CSV файл
        print("📖 Чтение данных из CSV файла...")
        movies_data = []
        
        with open(csv_file, 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            
            for row in csv_reader:
                # Преобразуем данные в нужный формат
                movie = {
                    'rank_position': int(row[''].strip()) if row[''].strip() else None,
                    'title': row['Title'].strip(),
                    'year': int(row['Year'].strip()) if row['Year'].strip() else None,
                    'genre': row['Genre'].strip(),
                    'duration': row['Duration'].strip(),
                    'origin': row['Origin'].strip(),
                    'director': row['Director'].strip(),
                    'imdb_rating': float(row['IMDB rating'].strip()) if row['IMDB rating'].strip() else None,
                    'rating_count': int(row['Rating count'].strip()) if row['Rating count'].strip() else None,
                    'imdb_link': row['IMDB link'].strip()
                }
                movies_data.append(movie)
        
        print(f"✅ Прочитано записей: {len(movies_data)}\n")
        
        # Вставляем данные в базу данных
        print("💾 Запись данных в базу данных...")
        db.insert_many("movies", movies_data)
        print(f"✅ Успешно записано {len(movies_data)} фильмов в базу данных\n")
        
        # Показываем статистику
        print("=" * 80)
        print("СТАТИСТИКА")
        print("=" * 80)
        
        total_movies = db.count("movies")
        print(f"\n📊 Всего фильмов в базе: {total_movies}")
        
        # Топ-10 фильмов по рейтингу
        print("\n🏆 Топ-10 фильмов по рейтингу:")
        top_movies = db.select(
            "movies",
            columns="rank_position, title, year, imdb_rating, director",
            where="imdb_rating IS NOT NULL"
        )
        # Сортируем по рейтингу
        top_movies = sorted(top_movies, key=lambda x: x['imdb_rating'], reverse=True)[:10]
        
        for i, movie in enumerate(top_movies, 1):
            print(f"   {i}. {movie['title']} ({movie['year']}) - "
                  f"⭐ {movie['imdb_rating']} - Реж: {movie['director']}")
        
        # Статистика по жанрам
        print("\n🎬 Количество фильмов по десятилетиям:")
        decades_query = """
            SELECT 
                (year / 10) * 10 as decade,
                COUNT(*) as count
            FROM movies
            WHERE year IS NOT NULL
            GROUP BY decade
            ORDER BY decade DESC
        """
        decades = db.execute(decades_query).fetchall()
        for decade in decades[:10]:  # Показываем последние 10 десятилетий
            decade_start = decade['decade']
            decade_end = decade_start + 9
            print(f"   {decade_start}-{decade_end}: {decade['count']} фильмов")
        
        # Самые популярные режиссёры
        print("\n🎥 Топ-10 режиссёров (по количеству фильмов):")
        directors_query = """
            SELECT 
                director,
                COUNT(*) as count,
                AVG(imdb_rating) as avg_rating
            FROM movies
            GROUP BY director
            ORDER BY count DESC, avg_rating DESC
            LIMIT 10
        """
        directors = db.execute(directors_query).fetchall()
        for i, director in enumerate(directors, 1):
            print(f"   {i}. {director['director']} - "
                  f"{director['count']} фильмов (средний рейтинг: {director['avg_rating']:.2f})")
        
        # Размер базы данных
        db_size = db.get_db_size()
        print(f"\n💾 Размер базы данных: {db_size} байт ({db_size / 1024:.2f} КБ)")


def search_movies(db_path: str, search_term: str):
    """
    Поиск фильмов по названию.
    
    Args:
        db_path: Путь к файлу базы данных
        search_term: Поисковый запрос
    """
    print("\n" + "=" * 80)
    print(f"🔍 ПОИСК ФИЛЬМОВ: '{search_term}'")
    print("=" * 80 + "\n")
    
    with Database(db_path) as db:
        # Проверяем существование таблицы
        if not db.table_exists("movies"):
            print("❌ Таблица 'movies' не найдена. Сначала импортируйте данные!")
            return
        
        # Поиск по названию
        results = db.select(
            "movies",
            where="title LIKE ?",
            params=(f"%{search_term}%",)
        )
        
        if results:
            print(f"✅ Найдено фильмов: {len(results)}\n")
            for movie in results:
                print(f"📽️  {movie['title']} ({movie['year']})")
                print(f"   Позиция: #{movie['rank_position']}")
                print(f"   Жанр: {movie['genre']}")
                print(f"   Режиссёр: {movie['director']}")
                print(f"   Рейтинг: ⭐ {movie['imdb_rating']}")
                print(f"   Длительность: {movie['duration']}")
                print(f"   Ссылка: {movie['imdb_link']}")
                print()
        else:
            print("❌ Фильмы не найдены")


def show_statistics(db_path: str):
    """
    Показывает детальную статистику по базе данных.
    
    Args:
        db_path: Путь к файлу базы данных
    """
    print("\n" + "=" * 80)
    print("📊 ДЕТАЛЬНАЯ СТАТИСТИКА")
    print("=" * 80)
    
    with Database(db_path) as db:
        if not db.table_exists("movies"):
            print("\n❌ Таблица 'movies' не найдена. Сначала импортируйте данные!")
            return
        
        # Общая статистика
        total = db.count("movies")
        print(f"\n📈 Всего фильмов: {total}")
        
        # Средний рейтинг
        avg_query = "SELECT AVG(imdb_rating) as avg_rating FROM movies"
        result = db.execute(avg_query).fetchone()
        print(f"⭐ Средний рейтинг: {result['avg_rating']:.2f}")
        
        # Диапазон годов
        year_query = "SELECT MIN(year) as min_year, MAX(year) as max_year FROM movies"
        years = db.execute(year_query).fetchone()
        print(f"📅 Диапазон лет: {years['min_year']} - {years['max_year']}")
        
        # Самый высокий рейтинг
        highest = db.select_one(
            "movies",
            where="imdb_rating = (SELECT MAX(imdb_rating) FROM movies)"
        )
        print(f"\n🏆 Самый высокий рейтинг:")
        print(f"   {highest['title']} ({highest['year']}) - ⭐ {highest['imdb_rating']}")
        
        # Самый новый фильм
        newest = db.select_one(
            "movies",
            where="year = (SELECT MAX(year) FROM movies)"
        )
        print(f"\n🆕 Самый новый фильм:")
        print(f"   {newest['title']} ({newest['year']}) - ⭐ {newest['imdb_rating']}")
        
        # Самый старый фильм
        oldest = db.select_one(
            "movies",
            where="year = (SELECT MIN(year) FROM movies)"
        )
        print(f"\n🎞️  Самый старый фильм:")
        print(f"   {oldest['title']} ({oldest['year']}) - ⭐ {oldest['imdb_rating']}")


def search_by_genre(db_path: str, genre: str):
    """
    Поиск фильмов по жанру с использованием pprint для красивого вывода.
    
    Args:
        db_path: Путь к файлу базы данных
        genre: Жанр для поиска (например: "Action", "Drama", "Thriller")
    
    Returns:
        list: Список найденных фильмов
    """
    print("\n" + "=" * 80)
    print(f"🎬 ПОИСК ФИЛЬМОВ ПО ЖАНРУ: '{genre}'")
    print("=" * 80 + "\n")
    
    with Database(db_path) as db:
        # Проверяем существование таблицы
        if not db.table_exists("movies"):
            print("❌ Таблица 'movies' не найдена. Сначала импортируйте данные!")
            return []
        
        # Поиск по жанру (жанры могут быть записаны как "Drama | Crime", поэтому используем LIKE)
        results = db.select(
            "movies",
            where="genre LIKE ?",
            params=(f"%{genre}%",)
        )
        
        if results:
            print(f"✅ Найдено фильмов: {len(results)}\n")
            
            # Преобразуем результаты в список словарей для красивого вывода
            movies_list = []
            for movie in results:
                movie_dict = {
                    'Позиция': movie['rank_position'],
                    'Название': movie['title'],
                    'Год': movie['year'],
                    'Жанр': movie['genre'],
                    'Режиссёр': movie['director'],
                    'Рейтинг': movie['imdb_rating'],
                    'Длительность': movie['duration'],
                    'Страна': movie['origin']
                }
                movies_list.append(movie_dict)
            
            # Используем pprint для красивого форматирования
            print("📋 Результаты поиска:\n")
            pprint(movies_list, width=100, sort_dicts=False)
            
            # Дополнительно выводим краткий список названий
            print("\n" + "=" * 80)
            print("📝 Краткий список найденных фильмов:")
            print("=" * 80)
            for i, movie in enumerate(results, 1):
                print(f"   {i}. «{movie['title']}» ({movie['year']}) - ⭐ {movie['imdb_rating']}")
            
            # Статистика по найденным фильмам
            avg_rating = sum(m['imdb_rating'] for m in results if m['imdb_rating']) / len(results)
            print(f"\n📊 Средний рейтинг найденных фильмов: ⭐ {avg_rating:.2f}")
            
            return movies_list
        else:
            print(f"❌ Фильмы с жанром '{genre}' не найдены")
            print("💡 Попробуйте другие жанры, например: Drama, Action, Thriller, Comedy, Crime")
            return []


def get_top_movies_after_year(db_path: str, year: int = 2015, limit: int = 10):
    """
    Выводит топ фильмов после указанного года по рейтингу.
    
    Args:
        db_path: Путь к файлу базы данных
        year: Год, после которого искать фильмы (по умолчанию 2015)
        limit: Количество фильмов для вывода (по умолчанию 10)
    
    Returns:
        list: Список найденных фильмов
    """
    print("\n" + "=" * 80)
    print(f"🏆 ТОП-{limit} ФИЛЬМОВ ПОСЛЕ {year} ГОДА ПО РЕЙТИНГУ")
    print("=" * 80 + "\n")
    
    with Database(db_path) as db:
        # Проверяем существование таблицы
        if not db.table_exists("movies"):
            print("❌ Таблица 'movies' не найдена. Сначала импортируйте данные!")
            return []
        
        # Получаем фильмы после указанного года, отсортированные по рейтингу
        query = """
            SELECT * FROM movies
            WHERE year > ?
            ORDER BY imdb_rating DESC, rating_count DESC
            LIMIT ?
        """
        results = db.execute(query, (year, limit)).fetchall()
        
        if results:
            print(f"✅ Найдено фильмов: {len(results)}\n")
            
            # Красиво выводим таблицу
            print("┌" + "─" * 4 + "┬" + "─" * 50 + "┬" + "─" * 6 + "┬" + "─" * 10 + "┐")
            print(f"│ {'№':<2} │ {'Название':<48} │ {'Год':<4} │ {'Рейтинг':<8} │")
            print("├" + "─" * 4 + "┼" + "─" * 50 + "┼" + "─" * 6 + "┼" + "─" * 10 + "┤")
            
            movies_list = []
            for i, movie in enumerate(results, 1):
                # Обрезаем название если слишком длинное
                title = movie['title']
                if len(title) > 46:
                    title = title[:43] + "..."
                
                print(f"│ {i:<2} │ {title:<48} │ {movie['year']:<4} │ ⭐ {movie['imdb_rating']:<6} │")
                
                # Сохраняем для возврата
                movie_dict = {
                    'Позиция': i,
                    'Название': movie['title'],
                    'Год': movie['year'],
                    'Жанр': movie['genre'],
                    'Режиссёр': movie['director'],
                    'Рейтинг': movie['imdb_rating'],
                    'Длительность': movie['duration'],
                    'Страна': movie['origin'],
                    'Ссылка': movie['imdb_link']
                }
                movies_list.append(movie_dict)
            
            print("└" + "─" * 4 + "┴" + "─" * 50 + "┴" + "─" * 6 + "┴" + "─" * 10 + "┘")
            
            # Детальная информация
            print("\n" + "=" * 80)
            print("📋 ДЕТАЛЬНАЯ ИНФОРМАЦИЯ")
            print("=" * 80 + "\n")
            
            for i, movie in enumerate(results, 1):
                print(f"{i}. «{movie['title']}» ({movie['year']})")
                print(f"   Рейтинг: ⭐ {movie['imdb_rating']} ({movie['rating_count']:,} голосов)")
                print(f"   Жанр: {movie['genre']}")
                print(f"   Режиссёр: {movie['director']}")
                print(f"   Длительность: {movie['duration']}")
                print(f"   Страна: {movie['origin']}")
                print(f"   IMDB: {movie['imdb_link']}")
                print()
            
            # Статистика
            avg_rating = sum(m['imdb_rating'] for m in results if m['imdb_rating']) / len(results)
            total_count = db.count("movies", where="year > ?", params=(year,))
            
            print("=" * 80)
            print("📊 СТАТИСТИКА")
            print("=" * 80)
            print(f"📈 Всего фильмов после {year} года: {total_count}")
            print(f"⭐ Средний рейтинг топ-{limit}: {avg_rating:.2f}")
            print(f"🏆 Лучший фильм: {results[0]['title']} ({results[0]['year']}) - ⭐ {results[0]['imdb_rating']}")
            
            return movies_list
        else:
            print(f"❌ Фильмы после {year} года не найдены")
            return []


def backup_database(db_path: str, backup_path: str = None):
    """
    Создаёт резервную копию базы данных.
    
    Args:
        db_path: Путь к файлу базы данных
        backup_path: Путь для резервной копии (опционально)
    
    Returns:
        str: Путь к созданной резервной копии
    """
    import shutil
    from datetime import datetime
    
    if backup_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = db_path.replace('.db', f'_backup_{timestamp}.db')
    
    print("\n" + "=" * 80)
    print("💾 СОЗДАНИЕ РЕЗЕРВНОЙ КОПИИ")
    print("=" * 80 + "\n")
    
    try:
        # Получаем размер исходной базы
        original_size = os.path.getsize(db_path) / 1024  # В КБ
        
        print(f"📂 Исходная БД: {db_path}")
        print(f"📊 Размер: {original_size:.2f} КБ")
        print(f"📂 Резервная копия: {backup_path}")
        print(f"\n⏳ Создание копии...")
        
        shutil.copy2(db_path, backup_path)
        
        backup_size = os.path.getsize(backup_path) / 1024
        print(f"✅ Резервная копия создана успешно!")
        print(f"📊 Размер копии: {backup_size:.2f} КБ")
        
        return backup_path
    except Exception as e:
        print(f"❌ Ошибка при создании резервной копии: {e}")
        raise


def restore_database(backup_path: str, db_path: str):
    """
    Восстанавливает базу данных из резервной копии.
    
    Args:
        backup_path: Путь к файлу резервной копии
        db_path: Путь к файлу базы данных
    """
    import shutil
    
    print("\n" + "=" * 80)
    print("♻️  ВОССТАНОВЛЕНИЕ ИЗ РЕЗЕРВНОЙ КОПИИ")
    print("=" * 80 + "\n")
    
    if not os.path.exists(backup_path):
        print(f"❌ Резервная копия не найдена: {backup_path}")
        return False
    
    try:
        backup_size = os.path.getsize(backup_path) / 1024
        
        print(f"📂 Резервная копия: {backup_path}")
        print(f"📊 Размер: {backup_size:.2f} КБ")
        print(f"📂 Восстановление в: {db_path}")
        print(f"\n⏳ Восстановление...")
        
        shutil.copy2(backup_path, db_path)
        
        restored_size = os.path.getsize(db_path) / 1024
        print(f"✅ База данных восстановлена успешно!")
        print(f"📊 Размер восстановленной БД: {restored_size:.2f} КБ")
        
        # Проверяем количество записей
        with Database(db_path) as db:
            count = db.count("movies")
            print(f"📊 Количество фильмов в БД: {count}")
        
        return True
    except Exception as e:
        print(f"❌ Ошибка при восстановлении: {e}")
        return False


def delete_old_movies(db_path: str, year_threshold: int = 2005):
    """
    Удаляет фильмы старше указанного года.
    
    Args:
        db_path: Путь к файлу базы данных
        year_threshold: Год (фильмы до этого года будут удалены)
    
    Returns:
        int: Количество удалённых фильмов
    """
    print("\n" + "=" * 80)
    print(f"🗑️  УДАЛЕНИЕ ФИЛЬМОВ СТАРШЕ {year_threshold} ГОДА")
    print("=" * 80 + "\n")
    
    with Database(db_path) as db:
        # Проверяем существование таблицы
        if not db.table_exists("movies"):
            print("❌ Таблица 'movies' не найдена!")
            return 0
        
        # Получаем информацию до удаления
        total_before = db.count("movies")
        old_movies_count = db.count("movies", where="year < ?", params=(year_threshold,))
        
        print(f"📊 Всего фильмов в БД: {total_before}")
        print(f"🎞️  Фильмов старше {year_threshold} года: {old_movies_count}")
        
        if old_movies_count == 0:
            print(f"✅ Фильмы старше {year_threshold} года не найдены")
            return 0
        
        # Показываем примеры фильмов, которые будут удалены
        print(f"\n📋 Примеры фильмов для удаления:")
        query = "SELECT * FROM movies WHERE year < ? LIMIT 5"
        old_movies = db.execute(query, (year_threshold,)).fetchall()
        
        for i, movie in enumerate(old_movies, 1):
            print(f"   {i}. «{movie['title']}» ({movie['year']}) - ⭐ {movie['imdb_rating']}")
        
        if old_movies_count > 5:
            print(f"   ... и ещё {old_movies_count - 5} фильмов")
        
        # Удаляем
        print(f"\n⏳ Удаление...")
        db.delete("movies", where="year < ?", params=(year_threshold,))
        
        # Проверяем результат
        total_after = db.count("movies")
        deleted = total_before - total_after
        
        print(f"\n✅ Удалено фильмов: {deleted}")
        print(f"📊 Осталось фильмов: {total_after}")
        
        return deleted


def optimize_database(db_path: str):
    """
    Оптимизирует базу данных командой VACUUM.
    
    Args:
        db_path: Путь к файлу базы данных
    
    Returns:
        tuple: (размер до, размер после) в КБ
    """
    print("\n" + "=" * 80)
    print("🔧 ОПТИМИЗАЦИЯ БАЗЫ ДАННЫХ (VACUUM)")
    print("=" * 80 + "\n")
    
    # Размер до оптимизации
    size_before = os.path.getsize(db_path) / 1024
    print(f"📊 Размер БД до оптимизации: {size_before:.2f} КБ")
    
    with Database(db_path) as db:
        print(f"⏳ Выполнение VACUUM...")
        db.vacuum()
    
    # Размер после оптимизации
    size_after = os.path.getsize(db_path) / 1024
    saved = size_before - size_after
    percent = (saved / size_before * 100) if size_before > 0 else 0
    
    print(f"\n✅ Оптимизация завершена!")
    print(f"📊 Размер БД после оптимизации: {size_after:.2f} КБ")
    print(f"💾 Освобождено места: {saved:.2f} КБ ({percent:.1f}%)")
    
    return size_before, size_after


def main():
    """
    Главная функция программы
    """
    # Загрузка переменных окружения
    load_dotenv()
    
    # Определяем пути
    csv_file = os.path.join(os.path.dirname(__file__), 'imdb_top_250.csv')
    db_path = os.path.join(os.path.dirname(__file__), 'base.db')
    
    # Импортируем данные из CSV
    import_csv_to_db(csv_file, db_path)
    
    # Показываем детальную статистику
    show_statistics(db_path)
    
    # Примеры поиска по названию
    search_movies(db_path, "Lord of the Rings")
    search_movies(db_path, "Godfather")
    search_movies(db_path, "Matrix")
    
    # Примеры поиска по жанру
    print("\n" + "=" * 80)
    print("ПРИМЕРЫ ПОИСКА ПО ЖАНРУ")
    print("=" * 80)
    
    search_by_genre(db_path, "Action")
    search_by_genre(db_path, "Thriller")
    search_by_genre(db_path, "Western")
    
    print("\n" + "=" * 80)
    print("✅ ПРОГРАММА ЗАВЕРШЕНА УСПЕШНО!")
    print("=" * 80)


if __name__ == "__main__":
    main()

