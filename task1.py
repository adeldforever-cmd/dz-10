from datetime import date, datetime, timedelta


def age_calculator():
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ВОЗРАСТА")
    print("=" * 50)

    # Запрашиваем дату рождения
    birth_str = input("Введите дату рождения (ДД.ММ.ГГГГ): ")
    birth_date = datetime.strptime(birth_str, "%d.%m.%Y").date()

    today = date.today()

    # Вычисляем возраст
    age_years = today.year - birth_date.year
    age_months = today.month - birth_date.month
    age_days = today.day - birth_date.day

    # Корректировка отрицательных значений
    if age_days < 0:
        age_months -= 1
        # Находим последний день предыдущего месяца
        last_day_prev_month = today.replace(day=1) - timedelta(days=1)
        age_days += last_day_prev_month.day

    if age_months < 0:
        age_years -= 1
        age_months += 12

    print(f"\n✓ Ваш возраст: {age_years} лет, {age_months} месяцев, {age_days} дней")

    # Вычисляем следующий день рождения
    next_birthday = date(today.year, birth_date.month, birth_date.day)
    if next_birthday < today:
        next_birthday = date(today.year + 1, birth_date.month, birth_date.day)

    days_until_birthday = (next_birthday - today).days

    print(f"✓ До следующего дня рождения осталось: {days_until_birthday} дней")

    # Дополнительно: сколько всего прожито дней
    days_alive = (today - birth_date).days
    print(f"✓ Всего прожито дней: {days_alive}")

    print("\n" + "=" * 50)


# Запуск программы
if __name__ == "__main__":
    age_calculator()