from fm_dc import FM

MY_PATH = "./res/to_calc.csv"


def read_fm_file(path):
    fms = []
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        # lines[1:] отсекает первую строку
        for line in lines[1:]:
            if line.strip():  # Проверка на пустую строку в конце файла
                obj = parse_raw(line.strip())
                fms.append(obj)
    return fms


def write_fm_file(path, all_fms):
    # Открываем файл для записи ('w')
    with open(path, "w", encoding="utf-8-sig") as f:
        # Записываем заголовок
        f.write("Марка;Поз.;Обозначение;Наименование;Кол.;Масса ед., кг; Прим.\n")
        for fm in all_fms:
            # Пишем результат __str__ и принудительно добавляем перенос строки \n
            f.write(str(fm) + "\n")
    print("Файл result.csv успешно сохранен!")


def parse_raw(raw):
    temp = raw.split(";")
    return init_FM(temp)


def init_FM(data):
    return FM(
        marka=data[0],
        B=float(data[1]),
        L=float(data[2]),
        H=float(data[3]),
        type_pdk1=data[4],
        quantity_pdk1=int(data[5]) if data[5] else 0,
        type_pdk2=data[6],
        quantity_pdk2=int(data[7]) if data[7] else 0,
        H_pdk=float(data[8]),
    )


def print_fms(all_fms):
    for fm in all_fms:
        print(fm)
    return
