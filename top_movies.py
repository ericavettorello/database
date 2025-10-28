"""
Скрипт для вывода топ фильмов после определённого года
"""
import os
import sys
from dotenv import load_dotenv
from main import get_top_movies_after_year

load_dotenv()

# Путь к базе данных
db_path = os.path.join(os.path.dirname(__file__), 'base.db')


def main():
    """
    Главная функция для вывода топ фильмов
    """
    # Параметры по умолчанию
    year = 2015
    limit = 10
    
    # Парсим аргументы командной строки
    if len(sys.argv) > 1:
        try:
            year = int(sys.argv[1])
        except ValueError:
            print("❌ Ошибка: год должен быть числом")
            return
    
    if len(sys.argv) > 2:
        try:
            limit = int(sys.argv[2])
        except ValueError:
            print("❌ Ошибка: количество фильмов должно быть числом")
            return
    
    # Выводим топ фильмов
    get_top_movies_after_year(db_path, year, limit)


if __name__ == "__main__":
    print("=" * 80)
    print("🎬 ТОП ФИЛЬМОВ ПО РЕЙТИНГУ")
    print("=" * 80)
    print("\nИспользование:")
    print("  python top_movies.py           # Топ-10 после 2015 года")
    print("  python top_movies.py 2010      # Топ-10 после 2010 года")
    print("  python top_movies.py 2015 20   # Топ-20 после 2015 года")
    print()
    
    main()

