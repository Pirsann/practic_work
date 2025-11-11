#Задание 1.1: Базовые операции

import random

numbers = [random.randint(1, 100) for _ in range(10)]
print(f"Исходный список: {numbers}")

total_sum = sum(numbers)
print(f"1. Сумма всех элементов: {total_sum}")

max_element = max(numbers)
print(f"2. Максимальный элемент: {max_element}")

min_element = min(numbers)
print(f"2. Минимальный элемент: {min_element}")

ascending_sorted = sorted(numbers)
print(f"3. Отсортированный по возрастанию: {ascending_sorted}")

descending_sorted = sorted(numbers, reverse=True)
print(f"3. Отсортированный по убыванию: {descending_sorted}")

odd_numbers = [num for num in numbers if num % 2 != 0]
print(f"4. Список после удаления четных чисел: {odd_numbers}")

#Задание 1.2: Работа с кортежами
my_tuple = (42, "hello", 3.14, True, [1, 2, 3])
print(f"Исходный кортеж: {my_tuple}")

try:
    my_tuple[0] = 100
except TypeError as e:
    print(f"1. Ошибка при изменении: {e}")

my_list = list(my_tuple)
print(f"2. Преобразованный список: {my_list}")

my_list.append("новый элемент")
print(f"3. Список после добавления: {my_list}")

new_tuple = tuple(my_list)
print(f"4. Новый кортеж: {new_tuple}")

#Задание 1.3: Простые вложенные структуры
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("1. Таблица 3x3:")
for row in matrix:
    print(row)

print("\n1. Красивый вывод:")
for row in matrix:
    print(" | ".join(str(x) for x in row))

total_sum = sum(sum(row) for row in matrix)
print(f"\n2. Сумма всех элементов: {total_sum}")

print("\n3. Суммы по строкам:")
for i, row in enumerate(matrix, 1):
    row_sum = sum(row)
    print(f"Строка {i}: {row} = {row_sum}")

#Задание 2.1: Обработка данных студентов
students = []
def add_student(name, surname, age, grades):
    student = {
        'name': name,
        'surname': surname,
        'age': age,
        'grades': grades
    }
    students.append(student)
    print(f"Добавлен: {name} {surname}")

def remove_student(name, surname):
    for student in students:
        if student['name'] == name and student['surname'] == surname:
            students.remove(student)
            print(f"Удален: {name} {surname}")
            return
    print(f"Не найден: {name} {surname}")

def show_averages():
    print("\nСредние баллы:")
    for student in students:
        avg = sum(student['grades']) / len(student['grades'])
        print(f"{student['name']}: {avg:.1f}")

def find_good_students(min_grade):
    print(f"\nСтуденты с баллом выше {min_grade}:")
    for student in students:
        avg = sum(student['grades']) / len(student['grades'])
        if avg > min_grade:
            print(f"{student['name']} {student['surname']}: {avg:.1f}")

def sort_by_grade():
    sorted_students = sorted(students, key=lambda s: sum(s['grades'])/len(s['grades']), reverse=True)
    
    print("\nРейтинг студентов:")
    for student in sorted_students:
        avg = sum(student['grades']) / len(student['grades'])
        print(f"{student['name']} {student['surname']}: {avg:.1f}")

add_student("Иван", "Петров", 20, [4, 5, 4])
add_student("Мария", "Иванова", 19, [5, 5, 5])
add_student("Алексей", "Сидоров", 21, [3, 4, 3])
show_averages()
find_good_students(4.0)
sort_by_grade()
remove_student("Алексей", "Сидоров")

# Задание 2.2: Библиотека книг
books = []
def add_book(title, author, year, genre):
    book = {'title': title, 'author': author, 'year': year, 'genre': genre, 'status': 'доступна'}
    books.append(book)
    print(f"✓ Добавлена: '{title}'")

def find_book(text):
    found = [b for b in books if text.lower() in b['title'].lower() or text.lower() in b['author'].lower()]
    print(f"\nНайдено по '{text}':")
    for book in found:
        status = "✓" if book['status'] == 'доступна' else "✗"
        print(f"  {status} '{book['title']}' - {book['author']}")
    return found

def set_status(title, status):
    for book in books:
        if book['title'].lower() == title.lower():
            book['status'] = status
            print(f"'{title}' теперь {status}")
            return
    print(f"✗ Книга '{title}' не найдена")

def show_genres():
    genres = {}
    for book in books:
        genre = book['genre']
        genres[genre] = genres.get(genre, 0) + 1
    
    print("\nКниги по жанрам:")
    for genre, count in genres.items():
        print(f"  {genre}: {count}")

def show_oldest():
    oldest = sorted(books, key=lambda x: x['year'])[:5]
    print("\nСамые старые книги:")
    for i, book in enumerate(oldest, 1):
        print(f"  {i}. '{book['title']}' ({book['year']})")

add_book("Мастер и Маргарита", "Булгаков", 1966, "Роман")
add_book("1984", "Оруэлл", 1949, "Антиутопия")
add_book("Гарри Поттер", "Роулинг", 1997, "Фэнтези")
add_book("Отцы и дети", "Тургенев", 1862, "Роман")

find_book("отцы")
set_status("1984", "выдана")
show_genres()
show_oldest()

# Задание 2.3: Матричные операции

import numpy as np

matrix_a = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])
matrix_b = np.array([
    [16, 15, 14, 13],
    [12, 11, 10, 9],
    [8, 7, 6, 5],
    [4, 3, 2, 1]
])

print("Сложение:\n", matrix_a + matrix_b)
print("Умножение на 3:\n", matrix_a * 3)
print("Транспонирование:\n", matrix_a.T)
print("Симметрична ли A:", np.array_equal(matrix_a, matrix_a.T))
print("Определитель 2x2:", np.linalg.det(matrix_a[:2, :2]))

# Задание 3.1: Анализ продаж

orders = [
    {
        'order_id': 1,
        'date': '2024-01-15',
        'customer_id': 'Челик',
        'items': [
            {'name': 'Ноутбук', 'quantity': 1, 'price': 50000},
            {'name': 'Мышь', 'quantity': 1, 'price': 1500}
        ],
        'status': 'доставлен'
    },
    {
        'order_id': 2,
        'date': '2024-01-15',
        'customer_id': 'Чувак',
        'items': [
            {'name': 'Телефон', 'quantity': 1, 'price': 30000},
            {'name': 'Чехол', 'quantity': 1, 'price': 500}
        ],
        'status': 'доставлен'
    },
    {
        'order_id': 3,
        'date': '2024-01-16',
        'customer_id': 'Челик',
        'items': [
            {'name': 'Наушники', 'quantity': 2, 'price': 2000},
            {'name': 'Мышь', 'quantity': 1, 'price': 1500}
        ],
        'status': 'доставлен'
    },
    {
        'order_id': 4,
        'date': '2024-01-17',
        'customer_id': 'Чувиха',
        'items': [
            {'name': 'Телефон', 'quantity': 1, 'price': 30000},
            {'name': 'Наушники', 'quantity': 1, 'price': 2000}
        ],
        'status': 'в обработке'
    }
]

def total_revenue():
    total = 0
    for order in orders:
        if order['status'] == 'доставлен':
            for item in order['items']:
                total += item['quantity'] * item['price']
    return total

def popular_product():
    products = {}
    for order in orders:
        for item in order['items']:
            name = item['name']
            products[name] = products.get(name, 0) + item['quantity']
    popular = max(products, key=products.get)
    return popular, products[popular]

def average_order():
    delivered = [order for order in orders if order['status'] == 'доставлен']
    if not delivered:
        return 0
    total = 0
    for order in delivered:
        order_total = sum(item['quantity'] * item['price'] for item in order['items'])
        total += order_total
    return total / len(delivered)

def sales_by_day():
    daily_sales = {}
    for order in orders:
        if order['status'] == 'доставлен':
            date = order['date']
            day_total = sum(item['quantity'] * item['price'] for item in order['items'])
            daily_sales[date] = daily_sales.get(date, 0) + day_total
    return daily_sales

def repeat_customers():
    customer_orders = {}
    for order in orders:
        customer = order['customer_id']
        customer_orders[customer] = customer_orders.get(customer, 0) + 1
    repeat = {customer: count for customer, count in customer_orders.items() if count > 1}
    return repeat

print("1. Общая выручка:", total_revenue())
print("2. Популярный товар:", popular_product())
print("3. Средний чек:", average_order())
print("4. Продажи по дням:", sales_by_day())
print("5. Повторные покупатели:", repeat_customers())

'''
# Задание 3.2: Игра "Морской бой"
import random
# Создаем поле и расставляем корабли
board = [['~']*10 for _ in range(10)]
ships = [(4,1), (3,2), (2,3), (1,4)]  # (размер, количество)
# Расставляем корабли на поле
for size, count in ships:  # Для каждого типа кораблей (размер и количество)
    for _ in range(count):  # Повторяем для каждого корабля этого типа
        while True:  # Бесконечный цикл пока не найдем место для корабля
            # Выбираем случайную начальную позицию
            row, col = random.randint(0,9), random.randint(0,9)
            # Выбираем случайное направление: H - горизонтально, V - вертикально
            direction = random.choice(['H','V'])
            # Проверяем можно ли разместить корабль в выбранной позиции
            can_place = True  # Предполагаем что можно разместить
            for i in range(size):  # Проверяем каждую клетку корабля
                r, c = row, col  # Начинаем от начальной позиции
                if direction == 'H': 
                    c += i  # Для горизонтального - увеличиваем столбец
                else: 
                    r += i  # Для вертикального - увеличиваем строку    
                # Если вышли за границы поля или клетка уже занята
                if r>9 or c>9 or board[r][c]!='~':
                    can_place = False  # Нельзя разместить
                    break  # Прерываем проверку
            # Если можно разместить корабль
            if can_place:
                for i in range(size):  # Для каждой клетки корабля
                    r, c = row, col  # Начинаем от начальной позиции
                    if direction == 'H': 
                        c += i  # Горизонтальное размещение
                    else: 
                        r += i  # Вертикальное размещение
                    board[r][c] = 'S'  # 'S' - обозначает корабль
                break  # Выходим из цикла while, переходим к следующему кораблю
# Создаем поле для отображения выстрелов игрока
target = [['~']*10 for _ in range(10)]  # Изначально все клетки неизвестны '~'
hits = 0  # Счетчик попаданий
# Общее количество клеток кораблей = сумма(размер * количество) для всех типов кораблей
total_ships = sum(size*count for size,count in ships)
# Игровой цикл: продолжается пока не все клетки кораблей не будут подбиты
while hits < total_ships:
    # Показываем поле для выстрелов
    print("  A B C D E F G H I J")  # Заголовок с буквами столбцов
    for i in range(10):  # Для каждой строки
        # Выводим номер строки (i+1) и все клетки этой строки через пробел
        print(f"{i+1:2}", ' '.join(target[i]))
    # Ход игрока
    try:  # Обрабатываем возможные ошибки ввода
        coord = input("Ваш ход (A5): ").upper()  # Получаем ввод и переводим в верхний регистр
        # Преобразуем координаты: буква -> число (A=0, B=1, ..., J=9)
        col = ord(coord[0]) - 65  # 65 - код буквы 'A' в ASCII
        row = int(coord[1:]) - 1  # Цифру преобразуем в индекс (1->0, 2->1, ...)
        # Проверяем не стрелял ли игрок уже в эту клетку
        if target[row][col] in ['X','O']:
            print("Уже стреляли!")
            continue  # Переходим к следующей итерации цикла
        # Проверяем попадание
        if board[row][col] == 'S':  # Если в этой клетке корабль
            print("Попадание!")
            target[row][col] = 'X'  # Отмечаем попадание на поле выстрелов
            hits += 1  # Увеличиваем счетчик попаданий
        else:  # Если промах
            print("Промах!")
            target[row][col] = 'O'  # Отмечаем промах на поле выстрелов
    except:  # Если произошла ошибка (неправильный формат ввода и т.д.)
        print("Ошибка! Используйте формат A5")
# Игра завершена - все корабли потоплены
print(f"Победа! Корабли потоплены за {hits} попаданий!")
'''

#Задание 3.3: Планировщик задач
tasks = []

def add(title, desc, priority, deadline, tags=[]):
    tasks.append({'title': title, 'desc': desc, 'priority': priority, 
                 'deadline': deadline, 'status': 'не начата', 'tags': tags})
    print(f"+ {title}")

def delete(title):
    for t in tasks:
        if t['title'].lower() == title.lower():
            tasks.remove(t)
            print(f"- {title}")
            return
    print(f"Не найдено: {title}")

def edit(title, **changes):
    for t in tasks:
        if t['title'].lower() == title.lower():
            t.update(changes)
            print(f"~ {title}")
            return
    print(f"Не найдено: {title}")

def filter_tasks(**filters):
    return [t for t in tasks if all(
        t.get(k) == v if k != 'tags' else all(tag in t.get('tags', []) for tag in v)
        for k, v in filters.items()
    )]

def sort_tasks(by='deadline'):
    if by == 'priority':
        order = {'высокий': 3, 'средний': 2, 'низкий': 1}
        return sorted(tasks, key=lambda x: order[x['priority']], reverse=True)
    return sorted(tasks, key=lambda x: x[by])

def search(text):
    text = text.lower()
    return [t for t in tasks if 
            text in t['title'].lower() or 
            text in t['desc'].lower() or
            any(text in tag.lower() for tag in t['tags'])]

def stats():
    total = len(tasks)
    status = {}
    for t in tasks:
        status[t['status']] = status.get(t['status'], 0) + 1
    return {'всего': total, 'статусы': status}

def show(task_list=None):
    for i, t in enumerate(task_list or tasks, 1):
        print(f"{i}. {t['title']} | {t['priority']} | {t['status']}")

if __name__ == "__main__":
    add("Проект", "Написать код", "высокий", "2024-01-25", ["работа"])
    add("Продукты", "Молоко, хлеб", "средний", "2024-01-20", ["дом"])
    add("Книга", "Прочитать", "низкий", "2024-02-01", ["учеба"])
    
    print("\nВсе задачи:")
    show()
    
    print("\nПоиск 'код':")
    show(search("код"))
    
    print("\nСтатистика:")
    print(stats())

# Задание 4.3: Граф городов и маршрутов
import math  # Импортируем математический модуль для вычислений

class CitySystem:  # Создаем класс для системы городов
    def __init__(self):  # Конструктор класса
        self.cities = {}  # Словарь для хранения городов
        self.routes = []  # Список для хранения маршрутов
    
    def add_city(self, name, population, x, y):  # Метод добавления города
        self.cities[name] = {'population': population, 'x': x, 'y': y}  # Сохраняем город в словарь
    
    def add_route(self, city_a, city_b, distance, time):  # Метод добавления маршрута
        if city_a in self.cities and city_b in self.cities:  # Проверяем что города существуют
            self.routes.append({'from': city_a, 'to': city_b, 'distance': distance, 'time': time})  # Добавляем маршрут
    
    def distance_between(self, city1, city2):  # Метод вычисления расстояния между городами
        x1, y1 = self.cities[city1]['x'], self.cities[city1]['y']  # Получаем координаты первого города
        x2, y2 = self.cities[city2]['x'], self.cities[city2]['y']  # Получаем координаты второго города
        return math.sqrt((x2-x1)**2 + (y2-y1)**2)  # Вычисляем евклидово расстояние
    
    def shortest_path(self, start, end):  # Метод поиска кратчайшего пути
        # Упрощенный алгоритм Дейкстры
        distances = {city: float('inf') for city in self.cities}  # Инициализируем все расстояния как бесконечность
        distances[start] = 0  # Расстояние до стартового города = 0
        visited = set()  # Множество посещенных городов
        
        while len(visited) < len(self.cities):  # Пока не посетили все города
            current = min((city for city in self.cities if city not in visited),  # Находим город с минимальным расстоянием
                         key=lambda city: distances[city])  # Ключ для сортировки - расстояние
            visited.add(current)  # Добавляем город в посещенные
            
            for route in self.routes:  # Перебираем все маршруты
                if route['from'] == current and route['to'] not in visited:  # Если маршрут из текущего города в непосещенный
                    new_dist = distances[current] + route['distance']  # Вычисляем новое расстояние
                    if new_dist < distances[route['to']]:  # Если новое расстояние короче
                        distances[route['to']] = new_dist  # Обновляем расстояние
        
        return distances[end] if distances[end] != float('inf') else "Нет пути"  # Возвращаем результат
    
    def cities_in_radius(self, city, radius):  # Метод поиска городов в радиусе
        result = []  # Список для результатов
        for other_city in self.cities:  # Перебираем все города
            if other_city != city:  # Исключаем исходный город
                dist = self.distance_between(city, other_city)  # Вычисляем расстояние
                if dist <= radius:  # Если расстояние в пределах радиуса
                    result.append((other_city, dist))  # Добавляем в результат
        return result  # Возвращаем список
    
    def is_connected(self):  # Метод проверки связности графа
        if not self.cities:  # Если нет городов
            return True  # Граф связный
        visited = set()  # Множество посещенных городов
        stack = [list(self.cities.keys())[0]]  # Начинаем с первого города
        
        while stack:  # Пока стек не пуст
            current = stack.pop()  # Берем город из стека
            if current not in visited:  # Если город не посещен
                visited.add(current)  # Добавляем в посещенные
                for route in self.routes:  # Перебираем маршруты
                    if route['from'] == current and route['to'] not in visited:  # Если маршрут из текущего города
                        stack.append(route['to'])  # Добавляем конечный город в стек
                    elif route['to'] == current and route['from'] not in visited:  # Если маршрут в текущий город
                        stack.append(route['from'])  # Добавляем начальный город в стек
        
        return len(visited) == len(self.cities)  # Проверяем что посетили все города
    
    def print_map(self):  # Простой текстовый вывод вместо визуализации
        print("=== КАРТА ГОРОДОВ И МАРШРУТОВ ===")
        print("Города:")
        for city, data in self.cities.items():  # Перебираем все города
            print(f"  {city}: население {data['population']}, координаты ({data['x']}, {data['y']})")
        
        print("\nМаршруты:")
        for route in self.routes:  # Перебираем все маршруты
            print(f"  {route['from']} -> {route['to']}: {route['distance']}km, {route['time']}ч")

# Использование
system = CitySystem()  # Создаем экземпляр системы

# Добавляем города
system.add_city("Москва", 12000000, 0, 0)  # Добавляем Москву
system.add_city("СПб", 5000000, 300, 100)  # Добавляем Санкт-Петербург
system.add_city("Казань", 1200000, 400, -50)  # Добавляем Казань
system.add_city("Сочи", 400000, 200, -300)  # Добавляем Сочи

# Добавляем маршруты
system.add_route("Москва", "СПб", 700, 8)  # Маршрут Москва-СПб
system.add_route("Москва", "Казань", 800, 10)  # Маршрут Москва-Казань
system.add_route("Москва", "Сочи", 1600, 20)  # Маршрут Москва-Сочи
system.add_route("СПб", "Казань", 1200, 15)  # Маршрут СПб-Казань

# Выводим информацию
system.print_map()  # Показываем текстовую карту

print("\n=== РАСЧЕТЫ ===")
print("Кратчайший путь Москва-Сочи:", system.shortest_path("Москва", "Сочи"))  # Вычисляем кратчайший путь
print("Города в радиусе 1000km от Москвы:", system.cities_in_radius("Москва", 1000))  # Ищем города в радиусе
print("Граф связный:", system.is_connected())  # Проверяем связность