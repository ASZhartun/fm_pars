import parser
import os
import sys

INPUT_PATH = "./res/to_calc.csv"


def run():
    input(
        "\nПрога ищет рядом с собой папку 'res', в которой должен лежать файл to_calc.csv, из которого она читает и маслает.\n Нажмите Enter, чтоб продолжить..."
    )
    fms = parser.read_fm_file(make_input_path())
    parser.write_fm_file(make_output_path(), fms)

    print(f"Успешно! Результат сохранен в: {make_output_path()}")
    input("\nНажмите Enter, чтобы выйти...")


def get_base_dir():
    """Находит реальный путь к папке с .exe или .py"""
    if getattr(sys, "frozen", False):
        # Если запущено как EXE — берем путь к EXE файлу
        return os.path.dirname(sys.executable)
    # Если запущен скрипт — берем путь к скрипту
    return os.path.dirname(os.path.abspath(__file__))


def make_input_path():
    # Теперь ищет в реальной папке рядом с EXE
    return os.path.join(get_base_dir(), "res", "to_calc.csv")


def make_output_path():
    # Сохраняет результат тоже рядом с EXE в папку res
    res_dir = os.path.join(get_base_dir(), "res")
    if not os.path.exists(res_dir):
        os.makedirs(res_dir)
    return os.path.join(res_dir, "result.csv")


run()

if __name__ == "__main__":
    run()
