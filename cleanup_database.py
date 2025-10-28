"""
Автоматический скрипт для:
1. Создания резервной копии БД
2. Удаления фильмов старше 2005 года
3. Оптимизации БД командой VACUUM
4. Возможности восстановления из резервной копии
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

# Пути
db_path = os.path.join(os.path.dirname(__file__), 'base.db')
backup_path = os.path.join(os.path.dirname(__file__), 'base_backup.db')


def cleanup_with_backup(year_threshold: int = 2005):
    """
    Выполняет полный цикл: резервное копирование, удаление старых фильмов, оптимизация
    
    Args:
        year_threshold: Год (фильмы до этого года будут удалены)
    """
    print("=" * 80)
    print("🔧 ОЧИСТКА И ОПТИМИЗАЦИЯ БАЗЫ ДАННЫХ")
    print("=" * 80)
    
    # Проверяем наличие базы данных
    if not os.path.exists(db_path):
        print(f"\n❌ База данных не найдена: {db_path}")
        return False
    
    try:
        # Шаг 1: Создаём резервную копию
        print("\n📍 ШАГ 1 из 3: Создание резервной копии")
        print("-" * 80)
        backup_file = backup_database(db_path, backup_path)
        print(f"✅ Резервная копия создана: {backup_file}")
        
        # Шаг 2: Удаляем старые фильмы
        print("\n📍 ШАГ 2 из 3: Удаление старых фильмов")
        print("-" * 80)
        deleted_count = delete_old_movies(db_path, year_threshold)
        
        if deleted_count == 0:
            print("\n💡 Нечего удалять, пропускаем оптимизацию")
            return True
        
        # Шаг 3: Оптимизируем базу
        print("\n📍 ШАГ 3 из 3: Оптимизация базы данных")
        print("-" * 80)
        size_before, size_after = optimize_database(db_path)
        
        # Итоговый отчёт
        print("\n" + "=" * 80)
        print("✅ ОПЕРАЦИЯ ЗАВЕРШЕНА УСПЕШНО")
        print("=" * 80)
        print("\n📊 Итоговый отчёт:")
        print(f"   🗑️  Удалено фильмов: {deleted_count}")
        print(f"   💾 Размер до: {size_before:.2f} КБ")
        print(f"   💾 Размер после: {size_after:.2f} КБ")
        print(f"   ✨ Освобождено: {size_before - size_after:.2f} КБ ({((size_before - size_after) / size_before * 100):.1f}%)")
        print(f"\n💾 Резервная копия: {backup_file}")
        print(f"   (Для восстановления запустите: python cleanup_database.py restore)")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        print(f"💡 Попробуйте восстановить БД из резервной копии:")
        print(f"   python cleanup_database.py restore")
        return False


def restore_from_backup():
    """Восстанавливает базу данных из резервной копии"""
    print("=" * 80)
    print("♻️  ВОССТАНОВЛЕНИЕ БАЗЫ ДАННЫХ")
    print("=" * 80)
    
    if not os.path.exists(backup_path):
        print(f"\n❌ Резервная копия не найдена: {backup_path}")
        print("\n💡 Создайте резервную копию, запустив:")
        print("   python cleanup_database.py backup")
        return False
    
    try:
        success = restore_database(backup_path, db_path)
        
        if success:
            print("\n" + "=" * 80)
            print("✅ БАЗА ДАННЫХ ВОССТАНОВЛЕНА")
            print("=" * 80)
            print("\n💡 Теперь база содержит все исходные фильмы")
        
        return success
        
    except Exception as e:
        print(f"\n❌ Ошибка при восстановлении: {e}")
        return False


def show_help():
    """Показывает справку по использованию"""
    print("=" * 80)
    print("📖 СПРАВКА - cleanup_database.py")
    print("=" * 80)
    print("\nИспользование:")
    print()
    print("  python cleanup_database.py              # Полная очистка с резервным копированием")
    print("  python cleanup_database.py cleanup      # То же самое")
    print("  python cleanup_database.py restore      # Восстановить из резервной копии")
    print("  python cleanup_database.py backup       # Только создать резервную копию")
    print("  python cleanup_database.py help         # Показать эту справку")
    print()
    print("Что делает полная очистка:")
    print("  1. 💾 Создаёт резервную копию БД")
    print("  2. 🗑️  Удаляет фильмы старше 2005 года")
    print("  3. 🔧 Оптимизирует БД командой VACUUM")
    print()
    print("Файлы:")
    print(f"  📂 База данных: {db_path}")
    print(f"  💾 Резервная копия: {backup_path}")
    print()
    print("=" * 80)


def main():
    """Главная функция"""
    # Определяем команду
    command = sys.argv[1].lower() if len(sys.argv) > 1 else 'cleanup'
    
    if command in ['help', '-h', '--help', '?']:
        show_help()
    
    elif command in ['cleanup', 'clean']:
        # Полная очистка с резервным копированием
        cleanup_with_backup(2005)
    
    elif command in ['restore', 'rollback']:
        # Восстановление из резервной копии
        restore_from_backup()
    
    elif command in ['backup', 'save']:
        # Только создать резервную копию
        print("=" * 80)
        print("💾 СОЗДАНИЕ РЕЗЕРВНОЙ КОПИИ")
        print("=" * 80)
        try:
            backup_file = backup_database(db_path, backup_path)
            print(f"\n✅ Резервная копия создана: {backup_file}")
        except Exception as e:
            print(f"\n❌ Ошибка: {e}")
    
    else:
        print(f"\n❌ Неизвестная команда: {command}")
        print("💡 Используйте: python cleanup_database.py help")


if __name__ == "__main__":
    main()

