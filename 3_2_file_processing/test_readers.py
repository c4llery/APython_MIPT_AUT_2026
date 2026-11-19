import sys
import argparse
import re

from utils.reader import image_reader as imread
from utils.reader import csv_reader, bin_reader, txt_reader, json_reader
from utils.processor import histogram
from utils.writer import csv_writer, bin_writer, txt_writer, image_writer, json_writer

from utils.image_toner import stat_correction, equalization, gamma_correction

RE_IMG = re.compile(r'^(img|png|jpg|jpeg|bmp)$')
RE_CSV = re.compile(r'^csv$')
RE_BIN = re.compile(r'^bin$')
RE_TXT = re.compile(r'^txt$')
RE_JSON = re.compile(r'^json$')


def print_args_1():
    print(type(sys.argv))
    if (len(sys.argv) > 1):
        for param in sys.argv[1:]:
            print(param, type(param))
    return sys.argv[1:]


def init_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument('-img', '--img_path', default='', help='Path to image')

    parser.add_argument('-p', '--path', default='', help='Input file path ')

    parser.add_argument('-t', '--transformation', default='', help='Transfotmation type')

    parser.add_argument('-a', '--alpha', default=1, help='alpha for gamma correction')

    parser.add_argument('-b', '--beta', default=0, help='beta for gamma correction')

    parser.add_argument('-o', '--output', help='Save file path')

    return parser


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    parser = init_parser()
    args = parser.parse_args(sys.argv[1:])

    image = None
    hist = None

    image = imread.read_data(args.img_path)
    hist = histogram.image_processing(image)

    hist_template = None

    file_type = args.path.split('.')[-1]

    alpha = float(args.alpha)
    beta = float(args.beta)

    if RE_IMG.match(file_type):
        img2 = imread.read_data(args.path)
        hist_template = histogram.image_processing(img2)
    elif RE_CSV.match(file_type):
        hist_template = csv_reader.read_data(args.path)
    elif RE_BIN.match(file_type):
        hist_template = bin_reader.read_data(args.path)
    elif RE_TXT.match(file_type):
        hist_template = txt_reader.read_data(args.path)
    elif RE_JSON.match(file_type):
        hist_template = json_reader.read_data(args.path)
    else:
        pass

    res_image = 0

    match args.transformation:
        case 'hist':
            res_image = stat_correction.processing(hist_template, image)
        case 'eq':
            res_image = equalization.processing(image)
        case 'gamma':
            res_image = gamma_correction.processing(image, alpha, beta)
        case _:
            pass

    image_writer.write_data(args.output, res_image)