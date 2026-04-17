class MyData:
    def __init__(self, data_list):
        self.data = data_list
        self.cursor = 0

    def __getitem__(self, index):
        return self.data[index]

    def __iter__(self):

        self.cursor = 0  # Скидаємо вказівник перед початком циклу
        return self

    def __next__(self):

        if self.cursor < len(self.data):
            result = self.data[self.cursor]
            self.cursor += 1
            return result
        else:
            raise StopIteration

my_collection = MyData(["Python", "Java", "C++", "Rust"])

print(f"Другий елемент (index 1): {my_collection[1]}")

print("\nПеребір через цикл for-in:")
for language in my_collection:
    print(f"- {language}")