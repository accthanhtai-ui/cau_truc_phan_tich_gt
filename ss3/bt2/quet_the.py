"""Nghiệp vụ nhật ký quẹt thẻ Viettel Tower."""

import re
import timeit


# Dữ liệu mẫu gồm 8 lượt từ 07:50 đến 13:30.
SAMPLE_LOGS = [
    ["VT1024", 470],  # 07:50
    ["VT2048", 480],  # 08:00
    ["VT1024", 485],  # 08:05
    ["VT3001", 510],  # 08:30
    ["VT2048", 555],  # 09:15
    ["VT1024", 720],  # 12:00
    ["VT3001", 725],  # 12:05
    ["VT4096", 810],  # 13:30
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Tạo nhật ký giả lập gồm n lượt để đo hiệu năng."""
    logs = []
    for i in range(n):
        logs.append([f"VT{i % 10000:04d}", (i * 17) % 1440])
    return logs


def format_time(minutes):
    """Đổi số phút từ 00:00 thành HH:MM."""
    gio = minutes // 60
    phut = minutes % 60
    return f"{gio:02d}:{phut:02d}"


def parse_time(time_text):
    """Kiểm tra và đổi HH:MM thành số phút; sai thì báo ValueError."""
    if not isinstance(time_text, str) or re.fullmatch(r"[0-9]{2}:[0-9]{2}", time_text) is None:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    gio = int(time_text[:2])
    phut = int(time_text[3:])

    if gio < 0 or gio > 23 or phut < 0 or phut > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return gio * 60 + phut


def validate_card(card_code):
    """Kiểm tra mã thẻ có dạng VT và 4 chữ số."""
    if not isinstance(card_code, str) or re.fullmatch(r"VT[0-9]{4}", card_code.strip().upper()) is None:
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    return card_code.strip().upper()


def latest_logs(logs, k_text):
    """Lấy tối đa k lượt mới nhất trước, không làm đổi nhật ký gốc."""
    text = str(k_text).strip()
    if not text.isdigit() or int(text) <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")

    k = int(text)
    return logs[-k:][::-1]


def add_log(logs, card_code, time_text):
    """Ghi lượt mới vào cuối nhật ký nếu mã và giờ hợp lệ."""
    ma_the = validate_card(card_code)
    so_phut = parse_time(time_text)

    if logs and so_phut < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({format_time(logs[-1][1])})"
        )

    log_moi = [ma_the, so_phut]
    logs.append(log_moi)
    return log_moi


def count_card(logs, card_code):
    """Đếm số lượt của một thẻ trong một lần duyệt."""
    ma_the = validate_card(card_code)
    dem = 0
    for log in logs:
        if log[0] == ma_the:
            dem += 1
    return dem


def busiest_hour(logs):
    """Tìm giờ có nhiều lượt nhất; dùng mảng 24 phần tử cố định."""
    if not logs:
        return None, 0

    dem_theo_gio = [0] * 24
    for log in logs:
        gio = log[1] // 60
        dem_theo_gio[gio] += 1

    gio_dong_nhat = 0
    so_luot_nhieu_nhat = dem_theo_gio[0]

    # Duyệt từ giờ 0 đến 23, chỉ cập nhật khi lớn hơn để ưu tiên giờ sớm.
    for gio in range(1, 24):
        if dem_theo_gio[gio] > so_luot_nhieu_nhat:
            gio_dong_nhat = gio
            so_luot_nhieu_nhat = dem_theo_gio[gio]

    return gio_dong_nhat, so_luot_nhieu_nhat


def benchmark():
    """Đo một lần gọi của hai thao tác trên 20k, 40k và 80k lượt."""
    ket_qua = []
    kich_thuoc = [20000, 40000, 80000]
    thoi_gian_truoc_dem = None
    thoi_gian_truoc_gio = None

    for n in kich_thuoc:
        logs = make_big_logs(n)
        # Chạy làm nóng trước, sau đó lấy trung vị 3 lần đo; mỗi lần chỉ gọi hàm một lần.
        count_card(logs, "VT0001")
        busiest_hour(logs)
        cac_lan_dem = timeit.repeat(lambda: count_card(logs, "VT0001"), number=1, repeat=3)
        cac_lan_gio = timeit.repeat(lambda: busiest_hour(logs), number=1, repeat=3)
        tg_dem = sorted(cac_lan_dem)[1] * 1000
        tg_gio = sorted(cac_lan_gio)[1] * 1000

        ti_le_dem = None if thoi_gian_truoc_dem is None else tg_dem / thoi_gian_truoc_dem
        ti_le_gio = None if thoi_gian_truoc_gio is None else tg_gio / thoi_gian_truoc_gio
        ket_qua.append((n, tg_dem, ti_le_dem, tg_gio, ti_le_gio))

        thoi_gian_truoc_dem = tg_dem
        thoi_gian_truoc_gio = tg_gio

    return ket_qua
