"""Các hàm nghiệp vụ cho Ahamove Batch Import CLI."""
import re


def make_stock():
    """Tạo danh sách năm mã đã có sẵn trong hệ thống."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(code):
    """Chuẩn hóa mã; mã hợp lệ có dạng AH và đúng sáu chữ số."""
    ma_chuan = code.strip().upper()
    if re.fullmatch(r"AH\d{6}", ma_chuan) is None:
        raise ValueError(code)
    return ma_chuan


def first_duplicate(codes):
    """Tìm lần lặp đầu tiên trong lô, trả về (vị_trí_lặp, vị_trí_gốc, mã)."""
    da_gap = {}
    for vi_tri, code in enumerate(codes, start=1):
        ma_chuan = normalize(code)
        if ma_chuan in da_gap:
            return vi_tri, da_gap[ma_chuan], ma_chuan
        da_gap[ma_chuan] = vi_tri
    return None


def check_batch(codes):
    """Kiểm tra lô và trả về thông tin lần lặp đầu tiên hoặc None."""
    return first_duplicate(codes)


def import_batch(stock, codes, known=None, positions=None):
    """Nhập mã mới; trả về (số_đã_thêm, danh_sách_mã_bị_bỏ)."""
    # Chuẩn hóa toàn bộ trước để lô sai không làm thay đổi stock.
    ma_chuan = [normalize(code) for code in codes]
    if not ma_chuan:
        raise ValueError("Lô không có mã nào")

    if known is None:
        known = set(stock)
    if positions is None:
        positions = {code: vi_tri for vi_tri, code in enumerate(stock, start=1)}

    da_them = 0
    bi_bo = []
    for code in ma_chuan:
        if code in known:
            bi_bo.append(code)
        else:
            stock.append(code)
            known.add(code)
            positions[code] = len(stock)
            da_them += 1

    return da_them, bi_bo


def find_code(code, positions):
    """Tra mã bằng từ điển positions; trả về vị trí hoặc None."""
    ma_chuan = normalize(code)
    return positions.get(ma_chuan)
