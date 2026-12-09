import re
import numpy as np
from PIL import Image


def is_image_file(filename):
    return re.search(r'\.(png|jpg|jpeg|bmp|gif|tiff?)$', filename, re.IGNORECASE) is not None


def load_and_binarize(path):
    if not is_image_file(path):
        raise ValueError(f"Файл {path} не является изображением")
    img = Image.open(path).convert('L')          
    arr = np.array(img)
    binary = (arr < 128).astype(np.uint8)
    return binary


def encode_patches(patch, threshold):
    s = np.mean(patch)
    return (s > threshold)
    

def split_into_patches(binary, p= 16):
    h, w = binary.shape
    n_rows, n_cols = h // p, w // p
    patches = np.zeros((n_rows, n_cols), dtype=np.uint8)
    for i in range(n_rows):
        for j in range(n_cols):
            patches[i, j] = encode_patches(binary[i*p:(i+1)*p, j*p:(j+1)*p], 0.5)
    print(f"{n_rows} рядов, {n_cols} столбцов")
    return patches, n_rows, n_cols



# ---------- 5. Развёртка строкой r'...' ----------
def build_raw_string(array):
    s = ''
    for elem in array:
        s += str(elem)
    return 'r' + '\'' + s + '\''


# ---------- 6. Поиск паттернов «крест» на сетке патчей ----------
CROSS_REGEX = r'10.10'  # заглушка — ниже объяснение

def count_cross_patterns(encoded: str, n_cols: int) -> int:
    """
    Ищем на сетке n_rows x n_cols паттерн:
        1 0 1
        0 0 0
        1 0 1
    На «линейной» строке (развёртка по строкам) это соответствует
    подстроке длиной 2*n_cols+3, но проще пройтись по сетке.
    """
    n_rows = len(encoded) // n_cols
    print(n_rows)
    grid = [list(encoded[i*n_cols:(i+1)*n_cols]) for i in range(n_rows)]

    # Регулярка для «креста» на блоке 3x3:
    cross_re = re.compile(
        r'1\s*0\s*1' +      # верхняя строка (соседи)
        r'0\s*0\s*0' +
        r'1\s*0\s*1',
        re.VERBOSE
    )

    count = 0
    for i in range(n_rows - 2):
        for j in range(n_cols - 2):
            window = (grid[i][j]   + grid[i][j+1]   + grid[i][j+2] +
                      grid[i+1][j] + grid[i+1][j+1] + grid[i+1][j+2] +
                      grid[i+2][j] + grid[i+2][j+1] + grid[i+2][j+2])
            print(window)
            if cross_re.fullmatch(window.replace('', '')) or window == '101000101':
                count += 1
    return count


# ---------- 7. Альтернатива: поиск напрямую регуляркой по строке ----------
def count_cross_via_regex(encoded: str, n_cols: int) -> int:
    """
    Строим регулярное выражение, которое находит «крест» в линейной
    развёртке по строкам. Ширина сетки = n_cols, поэтому между
    элементами разных строк ровно n_cols-1 «лишних» символов.
    """
    # Для сетки шириной n_cols «крест» занимает 3 строки по 3 позиции.
    # Позиции в линейной строке:
    #   k,       k+1,       k+2
    #   k+n_cols, k+n_cols+1, k+n_cols+2
    #   k+2*n_cols, k+2*n_cols+1, k+2*n_cols+2
    # Регулярка: 1 0 1 .{n_cols-3} 0 0 0 .{n_cols-3} 1 0 1
    gap = n_cols - 3
    pattern = (
        r'1' + r'0' + r'1' +
        r'.{%d}' % gap + r'0' + r'0' + r'0' +
        r'.{%d}' % gap + r'1' + r'0' + r'1'
    )
    return len(re.findall(pattern, encoded, flags=re.DOTALL))


# ---------- Демонстрация ----------
if __name__ == '__main__':
    path = 'image.png'
    p = 48

    binary = load_and_binarize(path)
    print(binary.shape)
    patches, n_rows, n_cols = split_into_patches(binary, p)
    print(build_raw_string(patches.reshape(-1)))

    # print(f"Количество патчей: {len(patches)}")
    # print(f"Развёртка: r'{encoded}'")

    # crosses = count_cross_patterns(build_raw_string(patches.reshape(-1)), n_cols)
    result = re.findall(rf"(?=(101.{{{w-3}}}000.{{{w-3}}}101))", build_raw_string(patches.reshape(-1)))
    print(result)
    # print(f"Найдено паттернов «крест»: {crosses}")
    
    
    
# print(count_cross_via_regex(grid_str, n_cols=5))  # должно быть 1