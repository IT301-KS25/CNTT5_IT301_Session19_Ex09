"""Tra cứu hàng loạt mã vận đơn ở bưu cục GHN bằng tìm kiếm nhị phân có đếm bước."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_strictly_sorted(codes):
    """True nếu codes tăng ngặt (đã xếp tăng dần, không có mã trùng)."""
    # Kiểm tra thứ tự: mỗi mã phải nhỏ hơn hẳn mã đứng sau
    for i in range(len(codes) - 1):
        if codes[i] >= codes[i + 1]:
            return False
    return True


def find_code(codes, code):
    """Tìm nhị phân code trong codes tăng ngặt; trả (vị trí hoặc None, số lần xét codes[mid])."""
    lo = 0
    hi = len(codes) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1  # đếm mỗi lần xét codes[mid], kể cả lần tìm thấy
        if codes[mid] == code:
            return mid, steps
        elif codes[mid] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, steps


def lookup_report(codes, queries):
    """List dòng báo cáo cho từng lượt tra và một dòng tổng; list mã sai thứ tự trả một dòng thông báo."""
    # Chỉ kiểm tra thứ tự một lần, trước khi tra
    if not is_strictly_sorted(codes):
        return ["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]

    lines = []
    count = 0
    binary_total = 0
    linear_total = 0
    for query in queries:
        code = normalize(query)
        if code == "":
            lines.append("(trống): bỏ qua")
            continue

        index, steps = find_code(codes, code)
        count += 1
        binary_total += steps  # cộng số bước nhị phân

        if index is None:
            linear_total += len(codes)  # tuần tự phải xét hết list
            lines.append(f"{code}: không có, {steps} bước")
        else:
            linear_total += index + 1  # tuần tự dừng tại vị trí tìm thấy
            lines.append(f"{code}: vị trí {index}, {steps} bước")

    lines.append(f"Tổng: {count} lượt, {binary_total} bước nhị phân, {linear_total} bước tuần tự")
    return lines


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]
    for line in lookup_report(codes, ["GH10088", " gh10021 ", "GH10230", "GH10100", "  "]):
        print(line)
    print(lookup_report(["GH10047", "GH10021", "GH10088"], ["GH10021"]))
    print(lookup_report(["GH10021", "GH10021"], ["GH10021"]))
    print(lookup_report([], ["GH10021"]))