"""Практическая работа №4. Работа с ветками в Git."""
from matrix_ops import FUNCTIONS
from menu import *


def main():
    """Меню"""
    rows = cols = None
    matrix = None

    while True:

        print("\n=== МЕНЮ ===")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выбор: ").strip()

        if choice == "1":
            rows, cols = input_size()
            matrix = None
            print(f"Размер: {rows}x{cols}")

        elif choice == "2":

            if rows is None:
                print("Сначала введите размер (п.1).")
                continue

            print("a) вручную  b) автоматически  c) назад")
            sub = input("Выбор: ").strip().lower()

            if sub == "a":
                matrix = create_manual(rows, cols)

            elif sub == "b":
                matrix = create_random(rows, cols)

            elif sub == "c":
                continue

            else:
                print("Неверный ввод.")
                continue

            print("Массив создан.")

        elif choice == "3":

            if matrix is None:
                print("Массив ещё не создан.")

            else:
                show(matrix)

        elif choice == "4":

            if matrix is None:
                print("Массив ещё не создан.")
                continue

            print("\nФункции:")

            for key, (desc, _) in FUNCTIONS.items():
                print(f"  {key}) {desc}")

            print("  n) назад")
            sub = input("Выбор: ").strip().lower()

            if sub == "n":
                continue

            if sub in FUNCTIONS:
                print("\nРезультат:")
                print(FUNCTIONS[sub][1](matrix))
                input("\nНажмите Enter для возврата...")

            else:
                print("Неверный ввод.")

        elif choice == "5":
            print("Выход.")
            break

        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()
