"""Giao diện dòng lệnh CGV Showtimes CLI."""
from suat_chieu import make_shows, sort_shows, book_ticket, available_shows


def print_main_menu():
    print("\n===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def print_shows(shows):
    for index, show in enumerate(shows, start=1):
        show_id, movie, time, room, seats = show
        print(f"{index}. {show_id} | {time} | {room} | {movie} | {seats} ghế")


def main():
    shows = make_shows()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Nhiều ghế trống nhất")
            print("3. Theo tên phim")
            criterion_text = input("Chọn tiêu chí (1-3): ").strip()
            try:
                criterion = int(criterion_text)
                print_shows(sort_shows(shows, criterion))
            except (ValueError, TypeError):
                print("Lỗi: Tiêu chí phải là 1, 2 hoặc 3")

        elif choice == "2":
            show_id = input("Mã suất: ").strip()
            ticket_text = input("Số vé: ").strip()
            try:
                ticket_count = int(ticket_text)
            except ValueError:
                # Đưa giá trị không hợp lệ qua nghiệp vụ để nhận thông báo đúng định dạng.
                ticket_count = 0
            success, message = book_ticket(shows, show_id, ticket_count)
            print(message if success else f"Lỗi: {message}")

        elif choice == "3":
            print_shows(available_shows(shows))

        elif choice == "4":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Chức năng phải là 1, 2, 3 hoặc 4")


if __name__ == "__main__":
    main()
