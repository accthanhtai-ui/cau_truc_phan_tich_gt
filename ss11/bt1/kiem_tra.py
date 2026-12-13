"""Kiểm tra tự động nghiệp vụ và luồng menu."""
import subprocess
import sys
from mau_in import check_template, add_template, make_templates


def run_tests():
    # Mục 1: các mẫu hợp lệ và không hợp lệ cơ bản.
    assert check_template("{ten_khach}")[0]
    assert not check_template("([)]")[0]

    # Mục 2: các bẫy thứ tự, vị trí và nháy kép.
    assert check_template('"{" "}"')[0]
    assert check_template('"{khong_tinh}"')[0]
    assert check_template('a)(')[1].startswith("Vị trí 2:")
    assert check_template("{[(")[1].startswith("Vị trí 3:")
    assert check_template("Giảm (10%]")[1] == (
        "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6"
    )
    assert check_template('abc "xyz')[1] == (
        "Vị trí 5: dấu nháy kép chưa được đóng"
    )

    # Mục 3: thêm mẫu hợp lệ, từ chối mẫu sai.
    templates = make_templates()
    assert add_template(templates, "{ma_don}")[0]
    assert not add_template(templates, "([)]")[0]
    assert not add_template(templates, "   ")[0]
    assert not add_template(templates, "x" * 201)[0]

    # Mục 4: mẫu đầu có đủ dữ liệu và mẫu có ngoặc trong chuỗi.
    assert len(make_templates()) == 3
    assert check_template('Ghi chú: "(ngoặc)" {ghi_chu}')[0]

    # Mục 5: chạy thử CLI với lựa chọn và dữ liệu sai/đúng.
    input_data = "\n".join([
        "1", "3", "2", "Tổng: {tong_tien", "3", "2",
        "Giảm (10%]", "3", "1", "Phí ship)", "2", "([)]",
        "2", "   ", "9", "3", "x", "4"
    ]) + "\n"
    result = subprocess.run(
        [sys.executable, "main.py"], input=input_data, text=True,
        capture_output=True, timeout=5
    )
    output = result.stdout
    assert result.returncode == 0
    assert "Khách: {ten_khach}" in output
    assert "Vị trí 7: dấu '{' chưa được đóng" in output
    assert "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6" in output
    assert "Không hợp lệ" in output
    assert "Mẫu in không được để trống" in output or "Mẫu in không hợp lệ" in output
    assert "Lựa chọn không hợp lệ" in output
    print("Đạt 5/5 mục kiểm tra.")


if __name__ == "__main__":
    run_tests()
