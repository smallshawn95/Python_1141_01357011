n = int(input("請輸入三角形的高度:"))
if n <= 0:
    print("輸入錯誤")
else:
    for i in range(1, n + 1):
        print(" " * (n - i), end='')
        for j in range(2 * i - 1):
            if (i > 1 and i < n) and (j > 0 and j < 2 * i - 2):
                print(" ", end='')
            else:
                print("*", end='')
        print()
