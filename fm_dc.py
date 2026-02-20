from dataclasses import dataclass
from barweb_dc import BarWeb
import math


@dataclass
class FM:
    marka: str
    B: float
    L: float
    H: float
    type_pdk1: str
    quantity_pdk1: int
    type_pdk2: str
    quantity_pdk2: int
    H_pdk: float
    pdk_naming: str = "ПДК"
    concrete_naming: str = "БТН"
    concrete_doc: str = "СТБ EN 206"
    prep_naming: str = "ПГК"
    anchor_naming: str = "АКБ"

    def fm_barweb(self):
        barweb = BarWeb(20, 20, int(self.B / 10), int(self.L / 10)).refresh()
        return (
            f"{self.marka};{barweb.naming};{barweb.doc};{barweb};1;{barweb.mass_of()};"
        )

    def fm_pdk1(self):
        if self.quantity_pdk1 > 0:
            return f"{self.marka};{self.pdk_naming};;Подколонник {self.type_pdk1};{self.quantity_pdk1};;;"
        else:
            # return f"{self.marka};;;;;;;"
            return ""

    def fm_pdk2(self):
        if self.quantity_pdk2 > 0:
            return f"{self.marka};{self.pdk_naming};;Подколонник {self.type_pdk2};{self.quantity_pdk2};;;"
        else:
            # return f"{self.marka};;;;;;;"
            return ""

    def fm_concrete(self):
        return f"{self.marka};{self.concrete_naming};{self.concrete_doc};Бетон класса С20/25 W4 F100;1; {round(self.B/1000*self.L/1000*self.H/1000, 2)};м3"

    def fm_prep(self):
        return f"{self.marka};{self.prep_naming};{self.concrete_doc};Бетон класса С8/10 (подготовка);1; {round((self.B+200)/1000*(self.L+200)/1000*self.H/1000, 2)};м3"

    def fm_anchor(self):
        return f"{self.marka};{self.anchor_naming};;Анкерный блок Peikko;1;;"

    def __str__(self):
        if self.fm_pdk2() == "":
            if self.fm_pdk1() == "":
                return (
                    self.fm_barweb()
                    + "\n"
                    + self.fm_concrete()
                    + "\n"
                    + self.fm_prep()
                    + "\n"
                    + self.fm_anchor()
                )
            else:
                return (
                    self.fm_barweb()
                    + "\n"
                    + self.fm_pdk1()
                    + "\n"
                    + self.fm_concrete()
                    + "\n"
                    + self.fm_prep()
                    + "\n"
                    + self.fm_anchor()
                )
        else:
            return (
                self.fm_barweb()
                + "\n"
                + self.fm_pdk1()
                + "\n"
                + self.fm_pdk2()
                + "\n"
                + self.fm_concrete()
                + "\n"
                + self.fm_prep()
                + "\n"
                + self.fm_anchor()
            )
