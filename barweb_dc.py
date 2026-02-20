from dataclasses import dataclass
import math

"""
При создании заполнять width (cm), length (cm), diam_long (mm), diam_short(mm)
"""


@dataclass
class BarWeb:
    diam_long: int
    diam_short: int
    width: int
    length: int
    class_long: str = "S500"  # без изменений
    class_short: str = "S500"  # без изменений
    step_long: int = 200  # без изменений
    step_short: int = 200  # без изменений
    long_release: int = 25
    short_release: int = 25
    barweb_type: str = "nС"
    quantity_long: int = 0
    quantity_short: int = 0
    density: float = 0.00785  # кг/см3
    doc: str = "ГОСТ 23279"
    naming: str = "СТК"
    mass_long: float = 0.0
    mass_short: float = 0.0

    def refresh(self):
        self.re_longs()
        self.re_shorts()
        return self

    def mass_of(self):
        return round(self.mass_long + self.mass_short, 2)

    def re_longs(self):
        self.quantity_long = self.width / (self.step_long / 10)
        if self.quantity_long % 1 == 0:
            self.quantity_long = int(self.quantity_long)
        else:
            self.quantity_long = int(self.quantity_long) + 1
        self.long_release = (
            int((self.width - (self.quantity_long - 1) * self.step_long / 10) / 2) * 10
        )
        self.mass_long = self.quantity_long * (
            self.density * self.length * (math.pi * (self.diam_long / 10) ** 2) / 4
        )
        return

    def re_shorts(self):
        self.quantity_short = self.length / (self.step_short / 10)
        if self.quantity_short % 1 == 0:
            self.quantity_short = int(self.quantity_short)
        else:
            self.quantity_short = int(self.quantity_short) + 1
        self.short_release = (
            int((self.length - (self.quantity_short - 1) * self.step_short / 10) / 2)
            * 10
        )
        self.mass_short = self.quantity_short * (
            self.density * self.width * (math.pi * (self.diam_short / 10) ** 2) / 4
        )
        return

    def info_longs_and_shorts(self):
        return f"d{self.diam_long}{self.class_long}-{self.step_long}/d{str(self.diam_short)}{self.class_short}-{self.step_short}"

    def dims(self):
        return f"{self.width}x{self.length}"

    def releases(self):
        return f"{self.long_release}/{self.short_release}"

    def __str__(self):
        return f"{self.barweb_type} {self.info_longs_and_shorts()} {self.dims()} {self.releases()}"

    def get_doc(self):
        return self.doc


# temp = BarWeb(16, 10, 110, 120)
# temp = temp.refresh()
# print(temp)
# print(f"longs: {temp.mass_long}")
# print(f"shorts: {temp.mass_short}")
# print(temp.mass_of())
