from datetime import date, datetime


def format_date_rus_verbal(d):
    """Формат: '10 апреля 2026 года'"""
    months_ru = {
        1: "января", 2: "февраля", 3: "марта", 4: "апреля",
        5: "мая", 6: "июня", 7: "июля", 8: "августа",
        9: "сентября", 10: "октября", 11: "ноября", 12: "декабря"
    }
    return f"{d.day} {months_ru[d.month]} {d.year} года"


def format_date_dd_mm_yyyy(d):
    """Формат: '10.04.2026'"""
    return d.strftime("%d.%m.%Y")


def format_date_yyyy_mm_dd(d):
    """Формат: '2026-04-10'"""
    return d.strftime("%Y-%m-%d")


def format_date_eng_short(d):
    """Формат: 'Apr 10, 2026'"""
    return d.strftime("%b %d, %Y")


def format_all(date_input):
    """
    Основная функция: принимает дату и выводит все форматы
    date_input может быть строкой "ДД.ММ.ГГГГ" или объектом date
    """
    if isinstance(date_input, str):
        try:
            d = datetime.strptime(date_input, "%d.%m.%Y").date()
        except ValueError:
            print("Ошибка: неверный формат даты. Используйте ДД.ММ.ГГГГ")
            return
    else:
        d = date_input

    print("\n" + "=" * 50)
    print("ФОРМАТИРОВАНИЕ ДАТЫ")
    print("=" * 50)
    print(f"Исходная дата: {d.strftime('%d.%m.%Y')}")
    print("-" * 50)
    print(f"1. Русский словесный:  \"{format_date_rus_verbal(d)}\"")
    print(f"2. ДД.ММ.ГГГГ:          \"{format_date_dd_mm_yyyy(d)}\"")
    print(f"3. ГГГГ-ММ-ДД:          \"{format_date_yyyy_mm_dd(d)}\"")
    print(f"4. Английский краткий:  \"{format_date_eng_short(d)}\"")
    print("=" * 50)


def interactive_mode():
    """Интерактивный режим: пользователь вводит даты"""
    print("=" * 50)
    print("ФОРМАТТЕР ДАТ - ИНТЕРАКТИВНЫЙ РЕЖИМ")
    print("=" * 50)

    while True:
        print("\n1. Ввести новую дату")
        print("2. Использовать сегодняшнюю дату")
        print("3. Выход")

        choice = input("Выбор (1-3): ")

        if choice == '1':
            date_str = input("Введите дату (ДД.ММ.ГГГГ): ")
            format_all(date_str)
        elif choice == '2':
            format_all(date.today())
        elif choice == '3':
            print("\nДо свидания!")
            break
        else:
            print("Неверный выбор")


def demo_mode():
    """Демонстрационный режим с примерами"""
    print("=" * 50)
    print("ФОРМАТТЕР ДАТ - ДЕМОНСТРАЦИЯ")
    print("=" * 50)

    test_dates = [
        "10.04.2026",
        "01.01.2025",
        "31.12.2024",
        date.today()
    ]

    for test_date in test_dates:
        format_all(test_date)


# Запуск программы
if __name__ == "__main__":
    print("Выберите режим работы:")
    print("1. Демонстрационный режим (готовые примеры)")
    print("2. Интерактивный режим (ввод своих дат)")

    mode = input("Ваш выбор (1-2): ")

    if mode == '1':
        demo_mode()
    else:
        interactive_mode()