a, b, c = map(int, input().split())
if b <= 7 and not b == 2:
    for i in range(1, b+1):
        if i % 2 == 0 and a < 30:
            a += 1
            print(f"{a}/{b}/{c}")
            break
        elif i % 2 !=0 and a < 31:
            a +=1
            print(f"{a}/{b}/{c}")
            break
elif 7 < b <= 12:
    for j in range(1, b+1):
        if j % 2 == 0 and a < 31:
            a +=1
            print(f"{a}/{b}/{c}")
            break
        elif j % 2 != 0 and a < 30:
            a +=1
            print(f"{a}/{b}/{c}")
            break
elif b == 2 and a < 29:
    a +=1
    print(f"{a}/{b}/{c}")
else:
    print("Invalid Date")