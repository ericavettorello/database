# 📚 Навигация по документации проекта

## 🎬 Search - IMDB Top 250 Database

Проект для работы с базой данных фильмов из топ-250 IMDB с использованием SQLite3.

---

## 📖 Документация

### Основная документация:

| Файл | Описание | Для кого |
|------|----------|----------|
| **[README.md](README.md)** | 📖 Полная документация проекта | Все пользователи |
| **[QUICKSTART.md](QUICKSTART.md)** | ⚡ Быстрый старт за 5 минут | Новички |
| **[USAGE.md](USAGE.md)** | 🎯 Подробное руководство по использованию | Разработчики |
| **[DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md)** | 🔧 Управление базой данных | Администраторы |
| **[SQL_OPERATORS_COMPARISON.md](SQL_OPERATORS_COMPARISON.md)** | ⚖️ Сравнение `=` и `LIKE` в SQL | Обучение |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | 📊 Резюме проекта и технические детали | Обзор |

---

## 🚀 Быстрые ссылки

### Для начинающих:
1. Начните с **[QUICKSTART.md](QUICKSTART.md)** - самый быстрый способ начать
2. Посмотрите примеры в **[EXAMPLES.md](EXAMPLES.md)**
3. Запустите `python demo.py` для демонстрации

### Для опытных:
1. Изучите **[USAGE.md](USAGE.md)** для всех возможностей
2. Посмотрите код в `database.py` и `main.py`
3. Изучите **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** для технических деталей

---

## 🔧 Основные файлы проекта

### Python-модули:
| Файл | Назначение |
|------|-----------|
| `database.py` | ⚙️ Модуль для работы с SQLite3 |
| `main.py` | 📦 Основные функции (импорт, поиск, статистика) |
| `search_by_title.py` | 🔍 CLI-скрипт поиска по названию |
| `top_movies.py` | 🏆 CLI-скрипт топ фильмов по году |
| `demo.py` | 🎬 Демонстрация всех функций |

### Данные:
| Файл | Описание |
|------|----------|
| `base.db` | 💾 База данных SQLite (250 фильмов) |
| `imdb_top_250.csv` | 📄 Исходные данные CSV |

---

## 📚 Структура документации

```
Документация/
├── INDEX.md (этот файл)          # 🗂️  Навигация
├── README.md                     # 📖 Основная документация
├── QUICKSTART.md                 # ⚡ Быстрый старт
├── USAGE.md                      # 🎯 Руководство
├── EXAMPLES.md                   # 📋 Примеры
└── PROJECT_SUMMARY.md            # 📊 Резюме
```

---

## 🎯 По задачам

### Хочу быстро начать работу:
→ **[QUICKSTART.md](QUICKSTART.md)** (5 минут)

### Хочу узнать все возможности:
→ **[USAGE.md](USAGE.md)** (15 минут)

### Хочу увидеть примеры:
→ **[EXAMPLES.md](EXAMPLES.md)** или запустите `python demo.py`

### Хочу понять структуру проекта:
→ **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** (10 минут)

### Хочу полную информацию:
→ **[README.md](README.md)** (20 минут)

### Хочу управлять базой данных:
→ **[DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md)** (15 минут)

### Хочу понять разницу между = и LIKE:
→ **[SQL_OPERATORS_COMPARISON.md](SQL_OPERATORS_COMPARISON.md)** (10 минут)

---

## 🔍 Основные функции

| Функция | Что делает | Где описано |
|---------|-----------|-------------|
| `search_movies()` | Поиск по названию | [USAGE.md](USAGE.md#1-поиск-по-названию) |
| `search_by_genre()` | Поиск по жанру | [USAGE.md](USAGE.md#2-поиск-по-жанру) |
| `get_top_movies_after_year()` | Топ фильмов по году | [USAGE.md](USAGE.md#3-топ-фильмов-по-году) |
| `import_csv_to_db()` | Импорт из CSV | [README.md](README.md#импорт-данных) |
| `show_statistics()` | Статистика БД | [README.md](README.md#статистика) |
| `backup_database()` | Резервное копирование | [DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md#1-создание-резервной-копии) |
| `restore_database()` | Восстановление БД | [DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md#2-восстановление-из-резервной-копии) |
| `delete_old_movies()` | Удаление старых фильмов | [DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md#3-удаление-старых-фильмов) |
| `optimize_database()` | Оптимизация (VACUUM) | [DATABASE_MANAGEMENT.md](DATABASE_MANAGEMENT.md#4-оптимизация-базы-vacuum) |

---

## ⚡ Самые частые команды

```bash
# Демонстрация всех функций
python demo.py

# Поиск фильма
python search_by_title.py "Matrix"

# Топ-10 после 2015
python top_movies.py

# Топ-5 после 2010
python top_movies.py 2010 5

# Управление БД
python cleanup_database.py        # Очистка и оптимизация
python cleanup_database.py restore # Восстановление
python manage_database.py          # Интерактивное меню
```

---

## 💡 Советы

### Новичкам:
1. Начните с `python demo.py`
2. Попробуйте примеры из [QUICKSTART.md](QUICKSTART.md)
3. Изучите примеры в [EXAMPLES.md](EXAMPLES.md)

### Продвинутым:
1. Изучите класс `Database` в `database.py`
2. Посмотрите кастомные запросы в [USAGE.md](USAGE.md)
3. Создайте свои функции на основе примеров

---

## 📊 Статистика документации

| Показатель | Значение |
|------------|----------|
| Всего документов | 6 файлов |
| Python модулей | 5 файлов |
| Примеров кода | 50+ |
| Примеров использования | 30+ |
| Страниц документации | ~40 |

---

## 🆘 Помощь

### Проблемы с кодировкой:
См. раздел "Решённые проблемы" в [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#решённые-проблемы)

### Не работает импорт:
См. раздел "Импорт данных" в [README.md](README.md#импорт-данных)

### Хочу создать свою функцию:
См. раздел "Кастомные запросы" в [USAGE.md](USAGE.md#кастомные-запросы)

---

## 🎓 Учебные материалы

Этот проект демонстрирует:
- ✅ Работу с SQLite3
- ✅ Создание классов и модулей
- ✅ Контекстные менеджеры
- ✅ Логирование
- ✅ Импорт данных из CSV
- ✅ CLI-интерфейсы
- ✅ Документирование кода

Подробнее в [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#учебные-цели-достигнуты)

---

## 🎉 Готовы начать?

**Выберите свой путь:**

- 🚀 **Быстрый старт** → [QUICKSTART.md](QUICKSTART.md)
- 📖 **Полная документация** → [README.md](README.md)
- 🎬 **Примеры** → [EXAMPLES.md](EXAMPLES.md) или `python demo.py`
- 🎯 **Все возможности** → [USAGE.md](USAGE.md)

---

**Успешной работы с проектом! 🎬**

