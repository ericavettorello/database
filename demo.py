"""
Демонстрационный скрипт использования всех функций поиска
"""
import os
from dotenv import load_dotenv
from main import search_movies, search_by_genre, get_top_movies_after_year

load_dotenv()

# Путь к базе данных
db_path = os.path.join(os.path.dirname(__file__), 'base.db')

print("=" * 80)
print("🎬 ДЕМОНСТРАЦИЯ ПОИСКА ФИЛЬМОВ")
print("=" * 80)

# 1. Поиск по названию
print("\n" + "🔍 " * 20)
print("ПРИМЕРЫ ПОИСКА ПО НАЗВАНИЮ")
print("🔍 " * 20)

search_movies(db_path, "Matrix")
search_movies(db_path, "Lord of the Rings")
search_movies(db_path, "Godfather")

# 2. Поиск по жанру
print("\n" + "🎭 " * 20)
print("ПРИМЕРЫ ПОИСКА ПО ЖАНРУ")
print("🎭 " * 20)

search_by_genre(db_path, "Western")
search_by_genre(db_path, "Animation")

# 3. Топ фильмов по году
print("\n" + "🏆 " * 20)
print("ПРИМЕРЫ ТОПОВ ПО ГОДУ")
print("🏆 " * 20)

get_top_movies_after_year(db_path, 2015, 5)
get_top_movies_after_year(db_path, 2010, 3)

print("\n" + "=" * 80)
print("✅ ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
print("=" * 80)
print("\n📖 Подробнее см. в README.md")

