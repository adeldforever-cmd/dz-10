from datetime import date, datetime, timedelta


class TaskScheduler:
    def __init__(self):
        """Инициализация пустого списка задач"""
        self.tasks = []

    def add_task(self):
        """Добавление новой задачи с проверкой формата даты"""
        print("\n--- Добавление новой задачи ---")
        name = input("Название задачи: ")

        while True:
            date_str = input("Дата выполнения (ДД.ММ.ГГГГ): ")
            try:
                task_date = datetime.strptime(date_str, "%d.%m.%Y").date()
                break
            except ValueError:
                print("Ошибка! Введите дату в формате ДД.ММ.ГГГГ")

        self.tasks.append({
            'date': task_date,
            'name': name,
            'created': date.today()
        })
        print(f"✓ Задача '{name}' добавлена на {date_str}")

    def show_today_tasks(self):
        """Показывает задачи на сегодня"""
        today = date.today()
        print("\n" + "=" * 50)
        print("ЗАДАЧИ НА СЕГОДНЯ")
        print("=" * 50)

        today_tasks = [t for t in self.tasks if t['date'] == today]

        if today_tasks:
            for i, task in enumerate(today_tasks, 1):
                print(f"{i}. {task['name']}")
        else:
            print("✓ Нет задач на сегодня. Отдыхайте!")

    def show_overdue_tasks(self):
        """Показывает просроченные задачи"""
        today = date.today()
        print("\n" + "=" * 50)
        print("ПРОСРОЧЕННЫЕ ЗАДАЧИ")
        print("=" * 50)

        overdue = [t for t in self.tasks if t['date'] < today]

        if overdue:
            for i, task in enumerate(overdue, 1):
                days_overdue = (today - task['date']).days
                print(f"{i}. {task['name']} (просрочено на {days_overdue} дн.)")
        else:
            print("✓ Просроченных задач нет")

    def show_next_7_days_tasks(self):
        """Показывает задачи на ближайшие 7 дней"""
        today = date.today()
        next_week = today + timedelta(days=7)
        print("\n" + "=" * 50)
        print("ЗАДАЧИ НА БЛИЖАЙШИЕ 7 ДНЕЙ")
        print("=" * 50)

        upcoming = [t for t in self.tasks if today < t['date'] <= next_week]
        upcoming.sort(key=lambda x: x['date'])

        if upcoming:
            for task in upcoming:
                days_left = (task['date'] - today).days
                date_str = task['date'].strftime("%d.%m.%Y")
                print(f"📅 {date_str} (через {days_left} дн.) - {task['name']}")
        else:
            print("✓ Нет задач на ближайшие 7 дней")

    def show_all_tasks(self):
        """Показывает все задачи"""
        print("\n" + "=" * 50)
        print("ВСЕ ЗАДАЧИ")
        print("=" * 50)

        if not self.tasks:
            print("Список задач пуст")
            return

        sorted_tasks = sorted(self.tasks, key=lambda x: x['date'])
        for task in sorted_tasks:
            status = ""
            today = date.today()
            if task['date'] < today:
                status = " [ПРОСРОЧЕНО]"
            elif task['date'] == today:
                status = " [СЕГОДНЯ]"

            print(f"{task['date'].strftime('%d.%m.%Y')}{status} - {task['name']}")

    def run(self):
        """Главное меню программы"""
        while True:
            print("\n" + "=" * 50)
            print("ПЛАНИРОВЩИК ЗАДАЧ")
            print("=" * 50)
            print("1. Добавить задачу")
            print("2. Задачи на сегодня")
            print("3. Просроченные задачи")
            print("4. Задачи на ближайшие 7 дней")
            print("5. Все задачи")
            print("6. Выход")
            print("-" * 50)

            choice = input("Ваш выбор (1-6): ")

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.show_today_tasks()
            elif choice == '3':
                self.show_overdue_tasks()
            elif choice == '4':
                self.show_next_7_days_tasks()
            elif choice == '5':
                self.show_all_tasks()
            elif choice == '6':
                print("\nДо свидания!")
                break
            else:
                print("Неверный выбор. Попробуйте снова.")


# Запуск программы
if __name__ == "__main__":
    # Добавляем несколько примеров для демонстрации
    scheduler = TaskScheduler()

    # Примеры задач (можно закомментировать)
    example_tasks = [
        ("15.04.2026", "Купить продукты"),
        ("21.04.2026", "Сдать домашнее задание"),
        ("22.04.2026", "Встреча с другом"),
        ("28.04.2026", "Записаться к врачу")
    ]

    for date_str, name in example_tasks:
        task_date = datetime.strptime(date_str, "%d.%m.%Y").date()
        scheduler.tasks.append({
            'date': task_date,
            'name': name,
            'created': date.today()
        })

    scheduler.run()