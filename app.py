HOC_PHI = 60000  # Sửa lại theo công thức: 10000 * (số cuối MSSV + 1)

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    pass


def xem_lop():
    pass


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False
if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print("ĐK hợp lệ L01:", dang_ky("L01", "SV01"))
    print("ĐK hợp lệ L01:", dang_ky("L01", "SV02"))
    print("ĐK trùng SV:", dang_ky("L01", "SV01"))
    print("ĐK quá sĩ số:", dang_ky("L01", "SV03"))
    print("ĐK sai mã lớp:", dang_ky("L99", "SV03"))
