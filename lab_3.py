# простое преобразование
def task1():
    """Создайте список квадратов чисел от 1 до 10 с использованием list comprehension."""
    squares = [x ** 2 for x in range(1, 10)]
    return squares


# фильтрация
def task2():
    """Получите список только чётных чисел из диапазона range(1, 20)."""
    even_numbers = [x for x in range(1, 20) if x % 2 == 0]
    return even_numbers


# работа со строками
def task3():
    """Создайте новый список, где все слова будут в верхнем регистре и длиннее 3 символов."""
    words = ["python", "Java", "c++", "Rust", "go"]
    filtered_words = [word.upper() for word in words if len(word) > 3]
    return filtered_words


# собственный итератор
class Countdown:
    """Итератор, который возвращает числа от n до 1."""

    def __init__(self, n):
        self.n = n
        self.current = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 1:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def task4():
    """Демонстрация работы итератора Countdown."""
    print("Countdown(5):", end=" ")
    for x in Countdown(5):
        print(x, end=" ")
    print()
    return list(Countdown(5))


# собственный генератор
def fibonacci(n):
    """Генератор, который возвращает первые n чисел Фибоначчи."""
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


def task5():
    """Демонстрация работы генератора fibonacci."""
    n = 10
    fib_numbers = list(fibonacci(n))
    return fib_numbers


#  калькулятор вкладов
from decimal import Decimal, getcontext


def calculate_deposit(principal, annual_rate, years):
    """
    Рассчитывает итоговую сумму вклада с ежемесячной капитализацией.

    Args:
        principal: начальная сумма вклада
        annual_rate: годовая процентная ставка
        years: срок вклада в годах

    Returns:
        tuple: (итоговая сумма, общая прибыль)
    """
    # Устанавливаем точность вычислений
    getcontext().prec = 10

    P = Decimal(str(principal))
    r = Decimal(str(annual_rate))
    t = Decimal(str(years))

    # Формула для ежемесячной капитализации: S = P * (1 + r/(12*100))^(12*t)
    monthly_rate = r / (Decimal('12') * Decimal('100'))
    months = Decimal('12') * t

    final_amount = P * (1 + monthly_rate) ** months
    profit = final_amount - P

    return final_amount, profit


def task6():
    """Финансовый калькулятор вкладов."""
    try:
        principal = float(input("Введите начальную сумму вклада (рубли): "))
        annual_rate = float(input("Введите годовую процентную ставку (%): "))
        years = float(input("Введите срок вклада (годы): "))

        final_amount, profit = calculate_deposit(principal, annual_rate, years)

        print(f"\nРезультаты расчета:")
        print(f"Начальная сумма: {principal:.2f} руб.")
        print(f"Годовая ставка: {annual_rate}%")
        print(f"Срок вклада: {years} лет")
        print(f"Итоговая сумма: {final_amount:.2f} руб.")
        print(f"Общая прибыль: {profit:.2f} руб.")

        return final_amount, profit

    except ValueError:
        print("Ошибка: введите корректные числовые значения")
        return None, None


# рациональные дроби
from fractions import Fraction


def task7():
    """Операции с дробями."""
    # Создаем дроби
    frac1 = Fraction(3, 4)
    frac2 = Fraction(5, 6)

    print(f"Дробь 1: {frac1}")
    print(f"Дробь 2: {frac2}")

    # Выполняем операции
    addition = frac1 + frac2
    subtraction = frac1 - frac2
    multiplication = frac1 * frac2
    division = frac1 / frac2

    print(f"\nРезультаты операций:")
    print(f"Сложение: {frac1} + {frac2} = {addition}")
    print(f"Вычитание: {frac1} - {frac2} = {subtraction}")
    print(f"Умножение: {frac1} * {frac2} = {multiplication}")
    print(f"Деление: {frac1} / {frac2} = {division}")

    return {
        'fraction1': frac1,
        'fraction2': frac2,
        'addition': addition,
        'subtraction': subtraction,
        'multiplication': multiplication,
        'division': division
    }


# текущая дата и время
from datetime import datetime


def task8():
    """Работа с текущей датой и временем."""
    now = datetime.now()

    current_datetime = now
    current_date = now.date()
    current_time = now.time()

    print(f"Текущая дата и время: {current_datetime}")
    print(f"Только текущая дата: {current_date}")
    print(f"Только текущее время: {current_time.strftime('%H:%M:%S')}")

    return {
        'datetime': current_datetime,
        'date': current_date,
        'time': current_time
    }


# разница дат
from datetime import date, timedelta


def task9():
    """Вычисление дней с рождения и до следующего дня рождения."""
    # Пример даты рождения (замените на свою)
    birth_date = date(1990, 5, 15)
    today = date.today()

    # Сколько дней прошло с момента рождения
    days_passed = (today - birth_date).days

    # Следующий день рождения в этом году
    next_birthday_this_year = date(today.year, birth_date.month, birth_date.day)

    # Если день рождения в этом году уже прошел, берем следующий год
    if next_birthday_this_year < today:
        next_birthday = date(today.year + 1, birth_date.month, birth_date.day)
    else:
        next_birthday = next_birthday_this_year

    # Сколько дней до следующего дня рождения
    days_to_next_birthday = (next_birthday - today).days

    print(f"Дата рождения: {birth_date}")
    print(f"Сегодня: {today}")
    print(f"Дней прошло с рождения: {days_passed}")
    print(f"Дней до следующего дня рождения: {days_to_next_birthday}")

    return {
        'birth_date': birth_date,
        'today': today,
        'days_passed': days_passed,
        'days_to_next_birthday': days_to_next_birthday
    }


# форматирование строк
def format_datetime(dt):
    """Форматирует объект datetime в строку."""
    # Русские названия месяцев
    months_ru = {
        1: 'января', 2: 'февраля', 3: 'марта', 4: 'апреля',
        5: 'мая', 6: 'июня', 7: 'июля', 8: 'августа',
        9: 'сентября', 10: 'октября', 11: 'ноября', 12: 'декабря'
    }

    day = dt.day
    month = months_ru[dt.month]
    year = dt.year
    time = dt.strftime('%H:%M')

    return f"Сегодня {day} {month} {year} года, время: {time}"


def task10():
    """Демонстрация форматирования даты и времени."""
    now = datetime.now()
    formatted = format_datetime(now)
    print(formatted)
    return formatted


def main():
 # Задание 1
    print("\n1. List comprehension (квадраты чисел):")
    print(task1())

    # Задание 2
    print("\n2. List comprehension (четные числа):")
    print(task2())

    # Задание 3
    print("\n3. List comprehension (строки в верхнем регистре):")
    print(task3())

    # Задание 4
    print("\n4. Собственный итератор Countdown:")
    task4()

    # Задание 5
    print("\n5. Собственный генератор Fibonacci:")
    fib_result = task5()
    print(f"Первые 10 чисел Фибоначчи: {fib_result}")

    # Задание 6
    print("\n6. Финансовый калькулятор вкладов:")
    print("(Для демонстрации используем тестовые данные)")
    test_principal = 100000
    test_rate = 7.5
    test_years = 3
    final, profit = calculate_deposit(test_principal, test_rate, test_years)
    print(f"Тестовый расчет: {test_principal} руб. под {test_rate}% на {test_years} лет")
    print(f"Итоговая сумма: {final:.2f} руб.")
    print(f"Прибыль: {profit:.2f} руб.")

    # Задание 7
    print("\n7. Fraction (рациональные дроби):")
    task7()

    # Задание 8
    print("\n8. DateTime (текущая дата и время):")
    task8()

    # Задание 9
    print("\n9. DateTime (разница дат):")
    task9()

    # Задание 10
    print("\n10. DateTime (форматирование строк):")
    task10()




if __name__ == "__main__":
    main()