"""Giao diện dòng lệnh Vinasun Fare CLI."""
from cuoc_taxi import (
    LIMITS, RATES, parse_distance, validate_vehicle, calculate_fare,
    calculate_many, format_money, format_km
)


def show_rates(vehicle):
    rates = RATES[vehicle]
    labels = ("đến 1.0 km", "đến 10.0 km", "đến 30.0 km", "trên 30.0 km")
    for index, (label, rate) in enumerate(zip(labels, rates), 1):
        print(f"Bậc {index} ({label}): {format_money(rate)}/km")


def main():
    vehicle = 4
    while True:
        print(f"===== VINASUN - TÍNH CƯỚC (XE {vehicle} CHỖ) =====")
        print("1. Xem bảng cước")
        print("2. Chọn loại xe")
        print("3. Tính cước một chuyến")
        print("4. Tính cước nhiều chuyến")
        print("5. Thoát")
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_rates(vehicle)
        elif choice == "2":
            try:
                selected = int(input("Chọn loại xe (4/7): ").strip())
                validate_vehicle(selected)
                vehicle = selected
                print(f"Đang tính cho xe {vehicle} chỗ")
            except (ValueError, TypeError):
                print("Lỗi: Loại xe phải là 4 hoặc 7")
        elif choice == "3":
            try:
                distance = parse_distance(input("Quãng đường (km): "))
                tier, fare = calculate_fare(distance, vehicle)
                print(f"{format_km(distance)} km | bậc {tier} | {format_money(fare)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                raw = input("Các quãng đường (km, cách nhau bằng dấu ;): ")
                results = calculate_many(raw, vehicle)
                distances = [parse_distance(item) for item in raw.split(";")]
                total = sum(fare for _, fare in results)
                for distance, (tier, fare) in zip(distances, results):
                    print(f"{format_km(distance)} km | bậc {tier} | {format_money(fare)}")
                print(f"Tổng {len(results)} chuyến: {format_money(total)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Lựa chọn chức năng phải từ 1 đến 5")
        print()


if __name__ == "__main__":
    main()
