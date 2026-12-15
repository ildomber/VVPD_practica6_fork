"""Операции над двухмерным массивом"""
import numpy as np

def sum_elements(m):
    """Сумма элементов каждого столбца и строки"""
    row_sums = m.sum(axis=1)
    col_sums = m.sum(axis=0)
    lines = ['Суммы строк:']

    for i, s in enumerate(row_sums):
        lines.append(f'строка {i}: {int(s)}')

    for j, s in enumerate(col_sums):
        lines.append(f'столбец {j}: {int(s)}')

    return "\n".join(lines)


def change_col(m):
    """19. Поменять местами первый и последний столбец."""
    m_arr = np.array(m, copy=True)
    temp = m_arr[:, 0].copy()
    m_arr[:, 0] = m_arr[:, -1]
    m_arr[:, -1] = temp
    return f"Массив после обмена столбцов:\n{m_arr}"


def main_diagonal(m):
    """Выводит сумму элементов главной диагонали"""
    return f'Сумма элементов главной диагонали: {int(np.trace(m))}'


def replace_first_sum(m):
    """Меняет элементы, меньшие суммы первой строки,на эту сумму"""
    first_row_sum = int(m[0].sum())
    res = m.copy()
    mask = res < first_row_sum
    res[mask] = first_row_sum
    return (f"Сумма первой строки: {first_row_sum}\n"
            f"Заменено элементов: {int(mask.sum())}\n"
            f"Результат:\n{res}")


def sum_not_zero_elements(m):
    """Считает суммы строк не равных нулю"""
    total = 0
    rows = []
    for i, row in enumerate(m):
        if not np.any(row == 0):
            rows.append(i)
            total += int(row[row > 0].sum())
    return (f"Строки без нулевых элементов: {rows}\n"
            f"Сумма положительных элементов в них: {total}")


FUNCTIONS = {
    "a": ("6.  Сумма элементов каждого столбца и строки", sum_elements),
    "b": ("19. Поменять местами первый и последний столбец", change_col),
    "c": ("23. Сумма элементов главной диагонали", main_diagonal),
    "d": ("29. Заменить элементы < суммы первой строки на эту сумму",
          replace_first_sum),
    "e": ("31. Сумма положительных элементов в строках без нулей",
          sum_not_zero_elements),
}
