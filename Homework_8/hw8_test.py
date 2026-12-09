"""
Домашнее задание 8.
- Проверка расширения файла через re
- Загрузка изображения, бинаризация
- Разбиение на патчи p×p
- Кодирование каждого патча в 1 бит
- Развёртка в строку r'...'
- Поиск паттернов «крест»:
      1 0 1
      0 0 0
      1 0 1
  двумя способами (через окна 3×3 и через re по линейной строке).
- Вывод сетки патчей, восстановленной из строки
- Тесты на синтетических изображениях
"""

import re
import numpy as np
from PIL import Image


# =========================================================
# 1. Проверка расширения файла через re
# =========================================================
def is_image_file(filename: str) -> bool:
    """Проверяет, что файл имеет расширение изображения (через re)."""
    return re.search(r'\.(png|jpg|jpeg|bmp|gif|tiff?)$', filename, re.IGNORECASE) is not None


# =========================================================
# 2. Загрузка и бинаризация
# =========================================================
def load_and_binarize(path: str) -> np.ndarray:
    """Загружает изображение в градациях серого и бинаризует (1 = чёрный)."""
    if not is_image_file(path):
        raise ValueError(f"Файл {path} не является изображением")
    img = Image.open(path).convert('L')
    arr = np.array(img)
    binary = (arr < 128).astype(np.uint8)
    return binary


# =========================================================
# 3. Разбиение на патчи p×p
# =========================================================
def split_into_patches(binary: np.ndarray, p: int = 16):
    """Разбивает изображение на непересекающиеся патчи p×p."""
    h, w = binary.shape
    n_rows, n_cols = h // p, w // p
    patches = np.zeros((n_rows, n_cols, p, p), dtype=np.uint8)
    for i in range(n_rows):
        for j in range(n_cols):
            patches[i, j] = binary[i*p:(i+1)*p, j*p:(j+1)*p]
    return patches, n_rows, n_cols


# =========================================================
# 4. Кодирование каждого патча в 1 бит
# =========================================================
def encode_patches(patches: np.ndarray, threshold: float = 0.5) -> str:
    """
    Кодирует каждый патч одним битом: '1', если доля чёрного >= threshold,
    иначе '0'. Возвращает линейную строку (развёртка по строкам).
    """
    n_rows, n_cols = patches.shape[:2]
    bits = []
    for i in range(n_rows):
        for j in range(n_cols):
            black_ratio = patches[i, j].mean()
            bits.append('1' if black_ratio >= threshold else '0')
    return ''.join(bits)


# =========================================================
# 5. Развёртка строкой r'...'
# =========================================================
def build_raw_string(encoded: str) -> str:
    """Возвращает строку в виде r'...' для печати."""
    return f"r'{encoded}'"


# =========================================================
# 5a. Восстановление матрицы из строки
# =========================================================
def decode_to_grid(encoded: str, n_cols: int) -> list[list[str]]:
    """Восстанавливает 2D-матрицу патчей из линейной строки."""
    n_rows = len(encoded) // n_cols
    grid = [list(encoded[i*n_cols:(i+1)*n_cols]) for i in range(n_rows)]
    return grid


# =========================================================
# 5b. Красивый вывод матрицы
# =========================================================
def print_grid(grid: list[list[str]], title: str = "Матрица патчей") -> None:
    """Печатает матрицу патчей: 1 → '█', 0 → '·'."""
    n_rows = len(grid)
    n_cols = len(grid[0]) if n_rows else 0

    print(f"\n=== {title} ({n_rows}×{n_cols}) ===")
    print("     " + " ".join(f"{j:2d}" for j in range(n_cols)))
    print("    " + "---" * n_cols)
    for i, row in enumerate(grid):
        cells = " ".join(" █" if c == '1' else " ·" for c in row)
        print(f"{i:3d} |{cells}")
    print()


# =========================================================
# 6. Поиск паттернов «крест» — через окна 3×3
# =========================================================
def count_cross_patterns(encoded: str, n_cols: int, verbose: bool = False) -> int:
    """
    Считает «кресты» на сетке патчей, перебирая все окна 3×3:
        1 0 1
        0 0 0
        1 0 1
    """
    if n_cols < 3:
        return 0
    n_rows = len(encoded) // n_cols
    if n_rows < 3:
        return 0

    grid = decode_to_grid(encoded, n_cols)

    if verbose:
        print_grid(grid, title="Сетка патчей (восстановлена из строки)")

    cross_re = re.compile(r'101000101')
    count = 0
    for i in range(n_rows - 2):
        for j in range(n_cols - 2):
            window = (
                grid[i][j]     + grid[i][j+1]     + grid[i][j+2] +
                grid[i+1][j]   + grid[i+1][j+1]   + grid[i+1][j+2] +
                grid[i+2][j]   + grid[i+2][j+1]   + grid[i+2][j+2]
            )
            if cross_re.fullmatch(window):
                count += 1
                if verbose:
                    print(f"  ✔ Крест найден: верхний левый угол окна ({i}, {j})")
    return count


# =========================================================
# 7. Поиск «крест» через re по всей линейной строке
# =========================================================
def count_cross_via_regex(encoded: str, n_cols: int, verbose: bool = False) -> int:
    """
    Ищет «крест» регулярным выражением по линейной развёртке.
    Использует lookahead (?=...), чтобы находить перекрывающиеся совпадения.
    """
    if n_cols < 3:
        return 0
    if len(encoded) < 2 * n_cols + 3:
        return 0

    if verbose:
        grid = decode_to_grid(encoded, n_cols)
        print_grid(grid, title="Сетка патчей (восстановлена из строки)")

    gap = n_cols - 3
    pattern = (
        r'(?=(' +
        r'101' + r'[\s\S]{%d}' % gap +
        r'000' + r'[\s\S]{%d}' % gap +
        r'101' +
        r'))'
    )
    matches = list(re.finditer(pattern, encoded))

    if verbose:
        for m in matches:
            row, col = divmod(m.start(), n_cols)
            print(f"  ✔ Крест найден: верхний левый угол окна ({row}, {col})")

    return len(matches)


# =========================================================
# 8. Синтетическое тестовое изображение по карте патчей
# =========================================================
def make_test_image(grid: np.ndarray, p: int = 16, path: str = 'test_cross.png') -> str:
    """Строит изображение по карте патчей (1 = чёрный патч, 0 = белый)."""
    img = np.kron(grid, np.ones((p, p), dtype=np.uint8))
    img = (1 - img) * 255
    Image.fromarray(img.astype(np.uint8), mode='L').save(path)
    return path


def save_grid_as_image(grid: list[list[str]], p: int = 16, path: str = 'grid.png') -> None:
    """Сохраняет сетку патчей как изображение."""
    arr = np.array([[int(c) for c in row] for row in grid], dtype=np.uint8)
    img = (1 - np.kron(arr, np.ones((p, p), dtype=np.uint8))) * 255
    Image.fromarray(img.astype(np.uint8), mode='L').save(path)


# =========================================================
# 9. Полный конвейер обработки одного файла
# =========================================================
def process_file(path: str, p: int = 16, threshold: float = 0.5, verbose: bool = True):
    if verbose:
        print(f"\n{'='*60}")
        print(f"Файл: {path}   (изображение? {is_image_file(path)})")
        print(f"{'='*60}")

    binary = load_and_binarize(path)
    patches, n_rows, n_cols = split_into_patches(binary, p)
    encoded = encode_patches(patches, threshold=threshold)

    if verbose:
        print(f"Сетка патчей: {n_rows} × {n_cols} = {n_rows * n_cols} патчей")
        print(f"Развёртка: {build_raw_string(encoded)}")

        grid = decode_to_grid(encoded, n_cols)
        print_grid(grid, title="Сетка патчей (собрана обратно из строки)")

    crosses_a = count_cross_patterns(encoded, n_cols, verbose=verbose)
    crosses_b = count_cross_via_regex(encoded, n_cols, verbose=False)

    if verbose:
        print(f"Крестов (через окна 3×3):  {crosses_a}")
        print(f"Крестов (через re):        {crosses_b}")

    assert crosses_a == crosses_b, \
        f"Расхождение методов: {crosses_a} vs {crosses_b}"
    return crosses_a


# =========================================================
# 10. Тесты
# =========================================================
def run_tests():
    print("\n" + "#" * 60)
    print("# ТЕСТЫ")
    print("#" * 60)

    p = 16

    # --- Тест 1. Пустая карта (нет крестов) ---
    grid_empty = np.zeros((5, 5), dtype=np.uint8)
    make_test_image(grid_empty, p=p, path='test_empty.png')
    n = process_file('test_empty.png', p=p, verbose=False)
    assert n == 0, f"Тест 1: ожидалось 0, получено {n}"
    print("✔ Тест 1 (пустая карта): 0 крестов")

    # --- Тест 2. Один крест в центре ---
    grid_one = np.zeros((5, 5), dtype=np.uint8)
    grid_one[1, 1] = 1; grid_one[1, 3] = 1
    grid_one[3, 1] = 1; grid_one[3, 3] = 1
    make_test_image(grid_one, p=p, path='test_one.png')
    n = process_file('test_one.png', p=p, verbose=False)
    assert n == 1, f"Тест 2: ожидалось 1, получено {n}"
    print("✔ Тест 2 (один крест): 1 крест")

    # --- Тест 3. Шахматка (крестов нет) ---
    grid_chess = np.zeros((6, 6), dtype=np.uint8)
    for i in range(6):
        for j in range(6):
            grid_chess[i, j] = (i + j) % 2
    make_test_image(grid_chess, p=p, path='test_chess.png')
    n = process_file('test_chess.png', p=p, verbose=False)
    assert n == 0, f"Тест 3: ожидалось 0, получено {n}"
    print("✔ Тест 3 (шахматка): 0 крестов")

    # --- Тест 4. Три разреженных креста ---
    grid_three = np.zeros((9, 9), dtype=np.uint8)
    # Крест 1: строки 0..2, столбцы 0..2
    grid_three[0, 0] = 1; grid_three[0, 2] = 1
    grid_three[2, 0] = 1; grid_three[2, 2] = 1
    # Крест 2: строки 0..2, столбцы 6..8 (зазор = 3 нулевых столбца)
    grid_three[0, 6] = 1; grid_three[0, 8] = 1
    grid_three[2, 6] = 1; grid_three[2, 8] = 1
    # Крест 3: строки 6..8, столбцы 3..5
    grid_three[6, 3] = 1; grid_three[6, 5] = 1
    grid_three[8, 3] = 1; grid_three[8, 5] = 1
    make_test_image(grid_three, p=p, path='test_three.png')
    n = process_file('test_three.png', p=p, verbose=False)
    assert n == 3, f"Тест 4: ожидалось 3, получено {n}"
    print("✔ Тест 4 (три креста): 3 креста")

    # --- Тест 5. Проверка is_image_file через re ---
    assert is_image_file('a.png')
    assert is_image_file('b.JPG')
    assert is_image_file('c.JPEG')
    assert not is_image_file('d.txt')
    assert not is_image_file('e')
    print("✔ Тест 5 (is_image_file через re): ок")

    # --- Тест 6. Сравнение обоих методов поиска крестов на «плотной» карте ---
    encoded = '1010101000000010101010000000001010000000000010100'  # 7×7
    n_cols = 7
    a = count_cross_patterns(encoded, n_cols)
    b = count_cross_via_regex(encoded, n_cols)
    assert a == b, f"Тест 6: методы расходятся: {a} vs {b}"
    print(f"✔ Тест 6 (плотная карта 7×7): оба метода дали {a} крестов")

    print("\n✔ ВСЕ ТЕСТЫ ПРОЙДЕНЫ")


# =========================================================
# 11. main
# =========================================================
if __name__ == '__main__':
    # --- если хотите запустить на своём файле: ---
    # crosses = process_file('example1.png', p=16, verbose=True)
    # print(f"Итого крестов: {crosses}")

    # --- запуск тестов на синтетических изображениях ---
    run_tests()