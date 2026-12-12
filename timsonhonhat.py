def tim_so_nho_nhat(a, b, c):
    if a < b and b < c:
        return f"{a} là số nhỏ nhất"
    else:
        if a < b and b > c:
            return f"{a} là số nhỏ nhất"
        elif b < c:
            return f"{b} là số nhỏ nhất"
        else:
            return f"{c} là số nhỏ nhất"


# Nhập từ bàn phím (nếu bài yêu cầu nhập 3 số nguyên dương)
a = int(input("Nhập số nguyên dương a: "))
b = int(input("Nhập số nguyên dương b: "))
c = int(input("Nhập số nguyên dương c: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Vui lòng nhập các số nguyên dương (lớn hơn 0).")
else:
    print(tim_so_nho_nhat(a, b, c))
    