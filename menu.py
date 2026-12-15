"""Меню, ввод и вывод."""
import numpy as np

def input_size():
    """Ввод ширины и высоты"""
    while True:
        try:
            w = int(input("Ширина (столбцы): "))
            h = int(input("Высота (строки): "))
            if w > 0 and h > 0:
                return h, w
            print("Размеры должны быть положительными.")
        except ValueError:
            print("Введите целое число.")


def create_manual(rows, cols):
    """Создает двухмерный массив с ручным вводом элементов"""
    m = np.zeros((rows, cols), dtype=int)
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    m[i, j] = int(input(f"Элемент [{i}][{j}]: "))
                    break
                except ValueError:
                    print("Нужно целое число.")
    return m


def create_random(rows, cols):
    """Создает двухмерный массив со случайными числами"""
    return np.random.randint(0, 101, size=(rows, cols))


def show(m):
    """Выводит массив на экран"""
    print("\nМассив:")
    print(m)
