"""
Скрипт для управления базой данных с возможностью резервного копирования и восстановления
"""
import os
import sys
from dotenv import load_dotenv
from main import (
    backup_database,
    restore_database,
    delete_old_movies,
    optimize_database
)
from database import Database

load_dotenv()

# Путь к базе данных
db_path = os.path.join(os.path.dirname(__file__), 'base.db')
backup_default = os.path.join(os.path.dirname(__file__), 'base_backup.db')


def show_menu():
    """Показывает главное меню"""
    print("\n" + "=" * 80)
    print("🎬 УПРАВЛЕНИЕ БАЗОЙ ДАННЫХ - IMDB TOP 250")
    print("=" * 80)
    print("\n📋 Доступные операции:")
    print()
    print("  1️⃣  Создать резервную копию БД")
    print("  2️⃣  Удалить фильмы старше 2005 года и оптимизировать")
    print("  3️⃣  Восстановить БД из резервной копии")
    print("  4️⃣  Показать статистику БД")
    print("  5️⃣  Оптимизировать БД (VACUUM)")
    print("  6️⃣  Список резервных копий")
    print("  0️⃣  Выход")
    print("\n" + "=" * 80)


def show_statistics():
    """Показывает статистику базы данных"""
    print("\n" + "=" * 80)
    print("📊 СТАТИСТИКА БАЗЫ ДАННЫХ")
    print("=" * 80 + "\n")
    
    if not os.path.exists(db_path):
        print("❌ База данных не найдена!")
        return
    
    try:
        size = os.path.getsize(db_path) / 1024
        print(f"📂 Файл: {db_path}")
        print(f"💾 Размер: {size:.2f} КБ")
        
        with Database(db_path) as db:
            if not db.table_exists("movies"):
                print("❌ Таблица 'movies' не найдена!")
                return
            
            total = db.count("movies")
            print(f"🎬 Всего фильмов: {total}")
            
            if total > 0:
                # Год самого старого фильма
                oldest = db.select_one("movies", where="year = (SELECT MIN(year) FROM movies)")
                print(f"🎞️  Самый старый: «{oldest['title']}» ({oldest['year']})")
                
                # Год самого нового фильма
                newest = db.select_one("movies", where="year = (SELECT MAX(year) FROM movies)")
                print(f"🆕 Самый новый: «{newest['title']}» ({newest['year']})")
                
                # Средний рейтинг
                avg_rating = db.execute("SELECT AVG(imdb_rating) as avg FROM movies").fetchone()['avg']
                print(f"⭐ Средний рейтинг: {avg_rating:.2f}")
                
                # Распределение по периодам
                print("\n📅 Распределение по периодам:")
                periods = [
                    ("До 1980", "year < 1980"),
                    ("1980-1989", "year >= 1980 AND year < 1990"),
                    ("1990-1999", "year >= 1990 AND year < 2000"),
                    ("2000-2009", "year >= 2000 AND year < 2010"),
                    ("2010-2019", "year >= 2010 AND year < 2020"),
                    ("2020+", "year >= 2020")
                ]
                
                for period_name, condition in periods:
                    count = db.count("movies", where=condition)
                    if count > 0:
                        percent = (count / total * 100)
                        print(f"   {period_name}: {count} ({percent:.1f}%)")
    
    except Exception as e:
        print(f"❌ Ошибка: {e}")


def list_backups():
    """Показывает список доступных резервных копий"""
    print("\n" + "=" * 80)
    print("💾 РЕЗЕРВНЫЕ КОПИИ")
    print("=" * 80 + "\n")
    
    directory = os.path.dirname(db_path)
    backups = []
    
    for filename in os.listdir(directory):
        if filename.endswith('.db') and 'backup' in filename.lower():
            filepath = os.path.join(directory, filename)
            size = os.path.getsize(filepath) / 1024
            
            # Пробуем получить количество фильмов
            try:
                with Database(filepath) as db:
                    count = db.count("movies") if db.table_exists("movies") else 0
            except:
                count = "?"
            
            backups.append((filename, size, count))
    
    if not backups:
        print("❌ Резервные копии не найдены")
        print("💡 Создайте резервную копию, выбрав пункт 1 в меню")
    else:
        print(f"✅ Найдено резервных копий: {len(backups)}\n")
        for i, (name, size, count) in enumerate(backups, 1):
            print(f"{i}. {name}")
            print(f"   💾 Размер: {size:.2f} КБ")
            print(f"   🎬 Фильмов: {count}")
            print()


def delete_and_optimize():
    """Удаляет старые фильмы и оптимизирует базу"""
    print("\n" + "=" * 80)
    print("⚠️  УДАЛЕНИЕ СТАРЫХ ФИЛЬМОВ И ОПТИМИЗАЦИЯ")
    print("=" * 80 + "\n")
    
    # Показываем текущую статистику
    print("📊 Текущее состояние БД:")
    with Database(db_path) as db:
        total = db.count("movies")
        old_count = db.count("movies", where="year < 2005")
        new_count = db.count("movies", where="year >= 2005")
    
    print(f"   Всего фильмов: {total}")
    print(f"   Фильмов до 2005: {old_count}")
    print(f"   Фильмов с 2005+: {new_count}")
    
    # Подтверждение
    print("\n⚠️  ВНИМАНИЕ!")
    print(f"   Будет удалено {old_count} фильмов (до 2005 года)")
    print(f"   Останется {new_count} фильмов (с 2005 года)")
    print("\n💡 Рекомендуется сначала создать резервную копию!")
    
    confirm = input("\n❓ Продолжить удаление? (yes/no): ").strip().lower()
    
    if confirm not in ['yes', 'y', 'да', 'д']:
        print("\n❌ Операция отменена")
        return
    
    # Удаляем старые фильмы
    deleted = delete_old_movies(db_path, 2005)
    
    if deleted > 0:
        # Оптимизируем базу
        size_before, size_after = optimize_database(db_path)
        
        # Итоговая статистика
        print("\n" + "=" * 80)
        print("📊 ИТОГОВАЯ СТАТИСТИКА")
        print("=" * 80)
        print(f"\n🗑️  Удалено фильмов: {deleted}")
        print(f"💾 Размер до оптимизации: {size_before:.2f} КБ")
        print(f"💾 Размер после оптимизации: {size_after:.2f} КБ")
        print(f"✨ Освобождено: {size_before - size_after:.2f} КБ")
        print(f"\n✅ Операция завершена успешно!")


def main():
    """Главная функция"""
    print("=" * 80)
    print("🎬 СИСТЕМА УПРАВЛЕНИЯ БАЗОЙ ДАННЫХ")
    print("=" * 80)
    
    # Проверяем наличие базы данных
    if not os.path.exists(db_path):
        print(f"\n❌ База данных не найдена: {db_path}")
        print("💡 Сначала импортируйте данные, запустив: python main.py")
        return
    
    while True:
        show_menu()
        
        choice = input("\n👉 Выберите действие (0-6): ").strip()
        
        if choice == '1':
            # Создать резервную копию
            try:
                backup_path = backup_database(db_path, backup_default)
                print(f"\n✅ Резервная копия сохранена: {backup_path}")
                input("\n📌 Нажмите Enter для продолжения...")
            except Exception as e:
                print(f"\n❌ Ошибка: {e}")
                input("\n📌 Нажмите Enter для продолжения...")
        
        elif choice == '2':
            # Удалить и оптимизировать
            delete_and_optimize()
            input("\n📌 Нажмите Enter для продолжения...")
        
        elif choice == '3':
            # Восстановить из резервной копии
            list_backups()
            backup_file = input("\n👉 Введите имя файла резервной копии (или Enter для base_backup.db): ").strip()
            
            if not backup_file:
                backup_file = backup_default
            else:
                backup_file = os.path.join(os.path.dirname(db_path), backup_file)
            
            if os.path.exists(backup_file):
                confirm = input("\n⚠️  Текущая база будет заменена! Продолжить? (yes/no): ").strip().lower()
                if confirm in ['yes', 'y', 'да', 'д']:
                    restore_database(backup_file, db_path)
                else:
                    print("\n❌ Операция отменена")
            else:
                print(f"\n❌ Файл не найден: {backup_file}")
            
            input("\n📌 Нажмите Enter для продолжения...")
        
        elif choice == '4':
            # Показать статистику
            show_statistics()
            input("\n📌 Нажмите Enter для продолжения...")
        
        elif choice == '5':
            # Оптимизировать БД
            confirm = input("\n⚠️  Выполнить оптимизацию (VACUUM)? (yes/no): ").strip().lower()
            if confirm in ['yes', 'y', 'да', 'д']:
                optimize_database(db_path)
            else:
                print("\n❌ Операция отменена")
            input("\n📌 Нажмите Enter для продолжения...")
        
        elif choice == '6':
            # Список резервных копий
            list_backups()
            input("\n📌 Нажмите Enter для продолжения...")
        
        elif choice == '0':
            # Выход
            print("\n" + "=" * 80)
            print("👋 До свидания!")
            print("=" * 80)
            break
        
        else:
            print("\n❌ Неверный выбор. Попробуйте снова.")
            input("\n📌 Нажмите Enter для продолжения...")


if __name__ == "__main__":
    main()

