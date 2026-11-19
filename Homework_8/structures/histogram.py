import copy
import re

import decoders.decoder
import encoders.encoder

"""
Стратегия (Strategy)
"""

RE_BIN = re.compile(r'^bin$')
RE_TXT = re.compile(r'^txt$')
RE_JSON = re.compile(r'^json$')
RE_CSV = re.compile(r'^csv$')
RE_IMAGE = re.compile(r'^(png|jpg|jpeg|bmp)$')


class Hist:
    @classmethod
    def read(cls, file_path):
        ext = file_path.rsplit('.', 1)[-1]
        if RE_BIN.match(ext):
            decoder = decoders.decoder.BinHistDecoder
        elif RE_TXT.match(ext):
            decoder = decoders.decoder.TxtHistDecoder
        elif RE_JSON.match(ext):
            decoder = decoders.decoder.JsonHistDecoder
        elif RE_CSV.match(ext):
            decoder = decoders.decoder.CsvHistDecoder
        elif RE_IMAGE.match(ext):
            decoder = decoders.decoder.ImageHistDecoder
        else:
            raise RuntimeError('Невозможно получить данные %s' % file_path)
        data = decoder.decode(file_path)
        return cls(data)

    @classmethod
    def write(cls, filename, data):
        ext = filename.rsplit('.', 1)[-1]
        if RE_BIN.match(ext):
            encoder = encoders.encoder.BinHistEncoder
        elif RE_TXT.match(ext):
            encoder = encoders.encoder.TxtHistEncoder
        elif RE_JSON.match(ext):
            encoder = encoders.encoder.JsonHistEncoder
        elif RE_CSV.match(ext):
            encoder = encoders.encoder.CsvHistEncoder
        elif RE_IMAGE.match(ext):
            encoder = encoders.encoder.ImageHistEncoder
        else:
            raise RuntimeError('Невозможно сохранить данные в формат %s' % filename)

        encoder.encode(filename, data)

    def __init__(self, data):
        self._data = data

    def get_data(self):
        return copy.deepcopy(self._data)


if __name__ == "__main__":
    # Тест чтения
    try:
        hist = Hist.read('./data/csv_test.csv')
        print("Успешно прочитано:", hist.get_data())

        # Тест записи в JSON
        Hist.write('./data/output_test.json', hist.get_data())
        print("Успешно записано в output_test.json")

        # Проверка обратного чтения
        hist2 = Hist.read('./data/output_test.json')
        print("Проверка чтения JSON:", hist2.get_data())

    except Exception as e:
        print(f"Ошибка: {e}")