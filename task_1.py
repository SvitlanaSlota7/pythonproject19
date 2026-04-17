def with_index(iterable, start=0):

    current_index = start
    for item in iterable:
        # yield повертає індекс, елемент і ставить функцію на паузу
        yield current_index, item
        current_index += 1

fruits = ['apple', 'banana', 'cherry']

print("Тест із початковим індексом 0 (за замовчуванням):")
for index, fruit in with_index(fruits):
    print(f"Індекс: {index}, Фрукт: {fruit}")

print("\nТест із початковим індексом 10:")
for index, fruit in with_index(fruits, start=10):
    print(f"Індекс: {index}, Фрукт: {fruit}")

result = list(with_index(fruits))
print(f"\nРезультат у вигляді списку: {result}")