import random


def make_data(kind, n, seed=15):
    """Tạo dữ liệu kiểm thử xác định, gồm n số nguyên khác nhau."""
    if n < 0:
        raise ValueError("n phải lớn hơn hoặc bằng 0")

    base = random.Random(seed).sample(range(max(1000, 10 * n)), n)

    if kind == "xáo trộn":
        return base
    if kind == "đã xếp":
        result = base[:]
        for i in range(1, len(result)):
            value = result[i]
            j = i - 1
            while j >= 0 and result[j] > value:
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = value
        return result
    if kind == "xếp ngược":
        result = make_data("đã xếp", n, seed)
        result.reverse()
        return result
    if kind == "gần xếp xong":
        result = make_data("đã xếp", n, seed)
        if n >= 2:
            rng = random.Random(seed + 1)
            for _ in range(5):
                k = rng.randrange(n - 1)
                result[k], result[k + 1] = result[k + 1], result[k]
        return result

    raise ValueError(f"Loại dữ liệu không hợp lệ: {kind}")


def count(algorithm, data):
    """Đếm phép so sánh hai phần tử, chỉ sắp xếp bản sao của data."""
    if algorithm not in ("selection", "bubble", "insertion"):
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm}")

    arr = data[:]
    comparisons = 0
    n = len(arr)

    if algorithm == "selection":
        for i in range(n - 1):
            min_index = i
            for j in range(i + 1, n):
                comparisons += 1
                if arr[j] < arr[min_index]:
                    min_index = j
            arr[i], arr[min_index] = arr[min_index], arr[i]

    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break

    else:  # insertion
        for i in range(1, n):
            value = arr[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if arr[j] > value:
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            arr[j + 1] = value

    return comparisons


def growth(algorithm, kind, n):
    if n < 2:
        return "Không đủ dữ liệu"

    first = count(algorithm, make_data(kind, n))
    second = count(algorithm, make_data(kind, 2 * n))
    ratio = second / first if first != 0 else 0
    return f"{first} -> {second} (×{ratio:.2f})"


def recommend(n):
    kinds = ("xáo trộn", "gần xếp xong", "đã xếp", "xếp ngược")
    algorithms = ("selection", "bubble", "insertion")
    names = ("Selection", "Bubble", "Insertion")
    lines = []

    for kind in kinds:
        values = [count(algorithm, make_data(kind, n)) for algorithm in algorithms]
        smallest = min(values)
        winners = [names[i] for i in range(3) if values[i] == smallest]

        if len(winners) == 3:
            winner_text = "như nhau"
        else:
            winner_text = " hoặc ".join(winners)

        lines.append(f"{kind}: {values[0]} / {values[1]} / {values[2]} -> {winner_text}")

    return "\n".join(lines)


if __name__ == "__main__":
    print(recommend(100))
    print("Insertion, gần xếp xong:", growth("insertion", "gần xếp xong", 100))
    print("Selection, đã xếp:", growth("selection", "đã xếp", 100))
    print("n = 1:", growth("insertion", "đã xếp", 1))

    sample_data = [988, 213, 11, 533, 753]
    print(sample_data, count("bubble", sample_data), sample_data)

    try:
        count("heap", [3, 1, 2])
    except ValueError as error:
        print(error)

    try:
        make_data("ngẫu nhiên", 5)
    except ValueError as error:
        print(error)
