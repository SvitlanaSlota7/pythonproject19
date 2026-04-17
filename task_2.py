def in_range(start, end=None, step=1):
    # Якщо передано лише один аргумент, він стає кінцем, а старт стає 0
    if end is None:
        actual_start = 0
        actual_end = start
    else:
        actual_start = start
        actual_end = end

    if step == 0:
        raise ValueError("in_range() крок (step) не може бути нулем")

    current = actual_start

    # Логіка для позитивного кроку
    if step > 0:
        while current < actual_end:
            yield current
            current += step
    # Логіка для негативного кроку
    else:
        while current > actual_end:
            yield current
            current += step

print("Один аргумент (0 до 5):", list(in_range(5)))
print("Два аргументи (2 до 8):", list(in_range(2, 8)))
print("Три аргументи з кроком (1 до 10 крок 2):", list(in_range(1, 10, 2)))
print("Зворотний порядок (10 до 0 крок -2):", list(in_range(10, 0, -2)))

# Перевірка порожнього діапазону
print("Порожній діапазон:", list(in_range(5, 2)))