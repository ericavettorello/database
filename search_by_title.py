"""
Скрипт для поиска фильмов по слову в названии
"""
import os
import sys
from dotenv import load_dotenv
from main import search_movies

load_dotenv()

# Путь к базе данных
db_path = os.path.join(os.path.dirname(__file__), 'base.db')


def main():
    """
    Главная функция для поиска фильмов
    """
    print("=" * 80)
    print("🎬 ПОИСК ФИЛЬМОВ ПО НАЗВАНИЮ")
    print("=" * 80)
    
    # Если передан аргумент командной строки, используем его
    if len(sys.argv) > 1:
        search_term = ' '.join(sys.argv[1:])
        search_movies(db_path, search_term)
    else:
        # Интерактивный режим
        print("\nВведите слово для поиска (или 'exit' для выхода):\n")
        
        while True:
            try:
                search_term = input("🔍 Поиск: ").strip()
                
                if search_term.lower() in ['exit', 'quit', 'выход']:
                    print("\n👋 До свидания!")
                    break
                
                if not search_term:
                    print("⚠️  Введите слово для поиска\n")
                    continue
                
                # Выполняем поиск
                search_movies(db_path, search_term)
                print("\n" + "-" * 80 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 До свидания!")
                break
            except Exception as e:
                print(f"\n❌ Ошибка: {e}\n")


if __name__ == "__main__":
    main()

