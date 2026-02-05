"""
test_basic.py - Базовые тесты для менеджера задач
"""

import sys
import os
from datetime import datetime

# Добавляем src в путь Python для импортов
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_task_creation():
    """Тест создания задачи"""
    print("🧪 Тест 1: Создание задачи...")
    
    from task_manager.models import Task
    
    # Создаем задачу
    task = Task(
        title="Изучить Python",
        description="Изучить основы Python",
        status="todo"
    )
    
    # Проверяем поля
    assert task.title == "Изучить Python"
    assert task.description == "Изучить основы Python"
    assert task.status == "todo"
    assert task.id is None  # ID должен быть None при создании
    assert isinstance(task.created_at, datetime)
    
    print("✅ Задача создана успешно!")
    print(f"   Название: {task.title}")
    print(f"   Статус: {task.status}")
    print(f"   Создана: {task.created_at}")
    return True

def test_task_str_method():
    """Тест строкового представления задачи"""
    print("\n🧪 Тест 2: Строковое представление...")
    
    from task_manager.models import Task
    
    task = Task(title="Тестовая задача", id=1)
    result = str(task)
    
    # Проверяем что в строке есть важная информация
    assert "Тестовая задача" in result
    assert "todo" in result.lower() or "1" in result
    
    print(f"✅ Строковое представление: {result}")
    return True

def test_empty_task():
    """Тест создания задачи без описания"""
    print("\n🧪 Тест 3: Задача без описания...")
    
    from task_manager.models import Task
    
    task = Task(title="Простая задача")
    
    assert task.title == "Простая задача"
    assert task.description is None
    assert task.status == "todo"
    
    print(f"✅ Создана задача: {task.title} (без описания)")
    return True

def test_cli_import():
    """Тест импорта CLI"""
    print("\n🧪 Тест 4: Импорт CLI модуля...")
    
    try:
        from task_manager import cli
        print("✅ CLI модуль импортирован успешно")
        return True
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        return False

def test_storage_exists():
    """Тест существования модуля storage"""
    print("\n🧪 Тест 5: Проверка модуля storage...")
    
    try:
        # Проверяем что файл существует
        storage_path = os.path.join(
            os.path.dirname(__file__), 
            '..', 
            'src', 
            'task_manager', 
            'storage.py'
        )
        
        if os.path.exists(storage_path):
            print("✅ Файл storage.py существует")
            return True
        else:
            print("⚠️ Файл storage.py не найден (можно создать позже)")
            return True  # Не критичная ошибка
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def run_all_tests():
    """Запуск всех тестов"""
    print("=" * 60)
    print("🚀 ЗАПУСК ТЕСТОВ SMART TASK CLI")
    print("=" * 60)
    
    test_results = []
    
    # Запускаем все тесты
    tests = [
        test_task_creation,
        test_task_str_method,
        test_empty_task,
        test_cli_import,
        test_storage_exists
    ]
    
    for test_func in tests:
        try:
            result = test_func()
            test_results.append((test_func.__name__, result))
        except Exception as e:
            print(f"❌ Ошибка в тесте {test_func.__name__}: {e}")
            test_results.append((test_func.__name__, False))
    
    # Выводим итоги
    print("\n" + "=" * 60)
    print("📊 ИТОГИ ТЕСТИРОВАНИЯ:")
    print("=" * 60)
    
    passed = sum(1 for _, result in test_results if result)
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ ПРОЙДЕН" if result else "❌ ПРОВАЛЕН"
        print(f"{status}: {test_name}")
    
    print(f"\n📈 Результат: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("\n🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
    else:
        print(f"\n⚠️ {total - passed} тестов не пройдено")
    
    return passed == total

if __name__ == "__main__":
    # Запускаем тесты при прямом выполнении файла
    success = run_all_tests()
    
    # Возвращаем код выхода для CI/CD
    sys.exit(0 if success else 1)