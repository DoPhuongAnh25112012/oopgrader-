import math

class TuLanh:
    def __init__(self, nhanhieu, maso, nuocsx, tkdien, dungtich, gia):
        self.nhanhieu = nhanhieu
        self.maso = maso
        self.nuocsx = nuocsx
        self.tk = tkdien
        self.dungtich = int(dungtich)
        self.gia = int(gia)

    def __str__(self):
        tk_str = "Có" if self.tk == True or self.tk == "True" else "Không"
        return (
            f"Nhãn hiệu: {self.nhanhieu}\n"
            f"Mã số: {self.maso}\n"
            f"Nước SX: {self.nuocsx}\n"
            f"T/K điện: {tk_str}\n"
            f"Dung tích: {self.dungtich}L\n"
            f"Giá: {self.gia}VNĐ"
        )