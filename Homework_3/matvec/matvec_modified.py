def mat_mat_mult(a, b):
    if not isinstance(a, list) or not isinstance(b, list):
        raise TypeError("Оба аргумента должны быть матрицами")
    
    a_y = len(a)
    a_x = len(a[0]) if a_y > 0 else 0
    b_y = len(b)
    b_x = len(b[0]) if b_y > 0 else 0
    
    if a_y == 0 or a_x == 0 or b_y == 0 or b_x == 0:
        raise ValueError("Матрицы не могут быть пустыми")
    
    if any(len(row) != a_x for row in a):
        raise ValueError("Все строки первой матрицы должны быть одинаковой длины")
    
    if any(len(row) != b_x for row in b):
        raise ValueError("Все строки второй матрицы должны быть одинаковой длины")
    
    if a_x != b_y:
        raise ValueError(f"Ошибка размерностей: число столбцов первой матрицы ({a_x}) "
                         f"должно быть равно числу строк второй ({b_y})")
    
    ans_mat = [[0 for _ in range(b_x)] for _ in range(a_y)]
    for i in range(a_y):
        for j in range(b_x):
            for k in range(a_x):
                if not isinstance(a[i][k], (int, float)) or not isinstance(b[k][j], (int, float)):
                    raise TypeError("Элементы матриц должны быть числами")
                ans_mat[i][j] += a[i][k] * b[k][j]
    return ans_mat


def mat_vec_mult(matr, vec):
    if not isinstance(matr, list) or not isinstance(vec, list):
        raise TypeError("Матрица и вектор должны быть списками")
    if not all(isinstance(row, list) for row in matr):
        raise TypeError("Матрица должна быть списком списков")
    
    if len(matr) == 0 or len(vec) == 0:
        raise ValueError("Матрица и вектор не могут быть пустыми")
    
    for i, row in enumerate(matr):
        if len(row) != len(vec):
            raise ValueError(f"Ошибка размерности: Строка {i} матрицы имеет длину {len(row)}, "
                             f"а вектор - {len(vec)}")
    
    res = []
    for i in range(len(matr)):
        ans = 0
        for j in range(len(matr[i])):
            if not isinstance(matr[i][j], (int, float)) or not isinstance(vec[j], (int, float)):
                raise TypeError("Элементы должны быть числами")
            ans += matr[i][j] * vec[j]
        res.append(ans)
    return res


def matrix_trace(matr):
    if not isinstance(matr, list) or not all(isinstance(row, list) for row in matr):
        raise TypeError("Матрица должна быть списком списков")
    if len(matr) == 0:
        raise ValueError("Матрица не может быть пустой")
    
    n = len(matr)
    for i, row in enumerate(matr):
        if len(row) != n:
            raise ValueError(f"Матрица должна быть квадратной. Строка {i} имеет длину {len(row)}, ожидалось {n}")
    
    total = 0
    for i in range(n):
        if not isinstance(matr[i][i], (int, float)):
            raise TypeError("Элементы матрицы должны быть числами")
        total += matr[i][i]
    return total


def dot_product(a, b):
    if not isinstance(a, list) or not isinstance(b, list):
        raise TypeError("Аргументы должны быть списками")
    if len(a) != len(b):
        raise ValueError(f"Ошибка размерности: Длины векторов не совпадают: {len(a)} и {len(b)}")
    if len(a) == 0:
        raise ValueError("Векторы не могут быть пустыми")
    
    ans = 0
    for i in range(len(a)):
        if not isinstance(a[i], (int, float)) or not isinstance(b[i], (int, float)):
            raise TypeError("Элементы векторов должны быть числами")
        ans += a[i] * b[i]
    return ans


def hist(vec, num_bins):
    if not isinstance(vec, list) or not isinstance(num_bins, int):
        raise TypeError("Вектор должен быть списком, число бинов - целым числом")
    if len(vec) == 0:
        raise ValueError("Вектор не может быть пустым")
    if num_bins <= 0:
        raise ValueError("Число бинов должно быть положительным")
    if not all(isinstance(x, (int, float)) for x in vec):
        raise TypeError("Все элементы вектора должны быть числами")
    
    hi, lo = max(vec), min(vec)
    if hi == lo:
        interval_width = 0
        bins = [0] * num_bins
        bins[0] = len(vec) 
        return bins
    
    interval_width = (hi - lo) / num_bins
    bins = [0] * num_bins
    for x in vec:
        idx = min(int((x - lo) / interval_width), num_bins - 1)
        bins[idx] += 1
    return bins


def conv(vec, kern):
    if not isinstance(vec, list) or not isinstance(kern, list):
        raise TypeError("Вектор и ядро должны быть списками")
    if len(kern) == 0:
        raise ValueError("Ядро не может быть пустым")
    if len(kern) > len(vec):
        raise ValueError(f"Ошибка размерности: Длина ядра ({len(kern)}) больше длины вектора ({len(vec)})")
    if not all(isinstance(x, (int, float)) for x in vec + kern):
        raise TypeError("Все элементы должны быть числами")
    
    res = [0 for _ in range(len(vec) - len(kern) + 1)]
    for i in range(len(res)):
        for j in range(len(kern)):
            res[i] += vec[i + j] * kern[j]
    return res


def work_with_files(file_name, option, data=''):
    if not isinstance(file_name, str):
        raise TypeError("Имя файла должно быть строкой")
    if option not in ('r', 'w'):
        raise ValueError(f"Неизвестная опция: {option}. Допустимо 'r' или 'w'")
    if not isinstance(data, str):
        raise TypeError("Данные для записи должны быть строкой")
    
    if option == 'r':
        try:
            with open(file_name, 'r', encoding='utf-8') as f:
                content = f.read()
                print(content)
                return content
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл '{file_name}' не найден")
        except PermissionError:
            raise PermissionError(f"Нет прав на чтение файла '{file_name}'")
        except OSError as e:
            raise OSError(f"Ошибка при чтении файла '{file_name}': {e}")
    
    elif option == 'w':
        try:
            with open(file_name, 'w', encoding='utf-8') as f:
                f.write(data)
        except PermissionError:
            raise PermissionError(f"Нет прав на запись в файл '{file_name}'")
        except OSError as e:
            raise OSError(f"Ошибка при записи в файл '{file_name}': {e}")


if __name__ == "__main__":
    print(mat_mat_mult([[2, -3, 1], [5, 4, -2]], [[-7, 5], [2, -1], [4, 3]]))
    print(mat_mat_mult([], []))
    print(mat_mat_mult(1, 1))
    print(mat_vec_mult([[1, 2, 3], [4, 5, 6]], [1, 1, 1]))
    print(matrix_trace([[1, 2], [3, 4]]))
    print(dot_product([1, 2, 3], [4, 5, 6]))
    print(hist([1, 1.8, 3, 4, 5], 5))
    print(conv([1, 2, 3, 4, 6], [-1, 0, -1]))
    print(mat_mat_mult([[2, -3, 1], [5, 4, -2]], [[-7, 5], [2, -1], [4, 3], [4, 4, 4]]))
    work_with_files('test.txt', 'w', '123\n123')
    work_with_files('test.txt', 'r')