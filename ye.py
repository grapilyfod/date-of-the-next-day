def next_date(a, b, c):
    if b <= 7 and not b == 2:
        for i in range(1, b + 1):
            if i % 2 == 0 and a < 30:
                a += 1
                return f"{a}/{b}/{c}"
            elif i % 2 != 0 and a < 31:
                a += 1
                return f"{a}/{b}/{c}"
    elif 7 < b <= 12:
        for j in range(1, b + 1):
            if j % 2 == 0 and a < 31:
                a += 1
                return f"{a}/{b}/{c}"
            elif j % 2 != 0 and a < 30:
                a += 1
                return f"{a}/{b}/{c}"
    elif b == 2 and a < 29:
        a += 1
        return f"{a}/{b}/{c}"
    else:
        return "Invalid Date"
a, b, c = map(int, input().split())
result = next_date(a, b, c)
print(result)
