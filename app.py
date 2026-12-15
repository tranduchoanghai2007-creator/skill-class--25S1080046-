HOC_PHI = 60000  # Đảm bảo khớp 10000 * (chữ số cuối MSSV + 1)

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_sv = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        tong_sv += so_sv
        print(f"{item['ma']} - {item['ten']}: {so_sv}/{item['si_so']}")
    return tong_sv * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    src = None
    dst = None
    for item in lop:
        if item["ma"] == lop_cu:
            src = item
        if item["ma"] == lop_moi:
            dst = item

    if src is None or dst is None:
        return False
    if ma_sv not in src["ds_sv"]:
        return False
    if len(dst["ds_sv"]) >= dst["si_so"] or ma_sv in dst["ds_sv"]:
        return False

    src["ds_sv"].remove(ma_sv)
    dst["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    dang_ky("L01", "SV01")
    dang_ky("L01", "SV02")
    dang_ky("L03", "SV03")
    dang_ky("L03", "SV04")

    print("Chuyển hợp lệ L01 -> L02:", chuyen_lop("SV01", "L01", "L02"))
    print("Chuyển vào lớp đầy L01 -> L03:", chuyen_lop("SV02", "L01", "L03"))
    print("Chuyển SV không có ở lớp cũ:", chuyen_lop("SV99", "L01", "L02"))
    print("Chuyển trùng lớp hiện tại:", chuyen_lop("SV01", "L02", "L02"))
    print("Tổng học phí:", xem_lop())
