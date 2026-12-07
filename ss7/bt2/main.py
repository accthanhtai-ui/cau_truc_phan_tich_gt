"""Giao diện dòng lệnh Ahamove Route CLI."""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def hien_thi(route):
    if not route:
        print("Lộ trình đang trống.")
    else:
        print(" -> ".join(f"{i}. {ten}" for i, ten in enumerate(route, 1)))


def doc_so(thong_bao):
    try:
        return int(input(thong_bao))
    except ValueError:
        return None


def main():
    route = make_route()
    while True:
        print("\n===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
        print("1. Xem lộ trình")
        print("2. Chèn điểm dừng")
        print("3. Xóa điểm dừng")
        print("4. Sắp lại lộ trình")
        print("5. Thoát")
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            hien_thi(route)
        elif chon == "2":
            vi_tri = doc_so("Vị trí chèn: ")
            ten = input("Tên điểm dừng: ")
            if vi_tri is None:
                print("Lỗi: Vị trí phải là số nguyên.")
            else:
                _, _, thong_bao = insert_stop(route, vi_tri, ten)
                print(thong_bao)
        elif chon == "3":
            vi_tri = doc_so("Vị trí xóa: ")
            if vi_tri is None:
                print("Lỗi: Vị trí phải là số nguyên.")
            else:
                _, _, _, thong_bao = remove_stop(route, vi_tri)
                print(thong_bao)
        elif chon == "4":
            print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
            thao_tac = input("Chọn thao tác: ").strip()
            if thao_tac == "1":
                doi_cho = reverse_route(route)
                print(f"Đã đảo ngược lộ trình ({doi_cho} lần đổi chỗ).")
            elif thao_tac == "2":
                k = doc_so("Bắt đầu từ điểm thứ k: ")
                if k is None:
                    print("Lỗi: Vị trí bắt đầu phải là số nguyên.")
                else:
                    _, doi_cho, thong_bao = rotate_route(route, k)
                    if thong_bao == "Đã xoay lộ trình.":
                        print(f"Đã xoay lộ trình ({doi_cho} lần đổi chỗ).")
                    else:
                        print(thong_bao)
            else:
                print("Lỗi: Thao tác sắp lại không hợp lệ.")
        elif chon == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5.")


if __name__ == "__main__":
    main()
