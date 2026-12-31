from kiem_tra_tac_dung_phu import check_input, ai_cheapest, ai_merge, ai_restock, ai_first


def test_detects_second_argument_mutation():
    def change_second(first, second):
        second.append(3)
    assert check_input(change_second, ([1], [2])) == "sửa tham số thứ 2: [2] → [2, 3]"


def test_reports_first_when_both_arguments_change():
    def change_both(first, second):
        first.append(10)
        second.append(20)
    assert check_input(change_both, ([1], [2])) == "sửa tham số thứ 1: [1] → [1, 10]"


def test_non_list_argument_is_compared():
    def change_value(value):
        return value + 1
    assert check_input(change_value, (7,)) == "giữ nguyên dữ liệu"


def test_function_without_arguments():
    def no_args():
        return 42
    assert check_input(no_args, ()) == "giữ nguyên dữ liệu"


def test_mutate_then_restore_is_unchanged_at_end():
    def restore(items):
        items.append(9)
        items.pop()
    assert check_input(restore, ([1, 2],)) == "giữ nguyên dữ liệu"


def test_mutate_then_raise_is_reported():
    def mutate_then_fail(items):
        items.append(9)
        raise ValueError("failed")
    assert check_input(mutate_then_fail, ([1],)) == (
        "sửa tham số thứ 1: [1] → [1, 9] (hàm báo ValueError)"
    )


def test_raise_without_mutation_is_reported():
    assert check_input(ai_first, ([],)) == "giữ nguyên dữ liệu (hàm báo IndexError)"
