n = int(input("請輸入矩陣高度:"))
if n <= 0:
    print("輸入錯誤")
else:
    x = 1
    for i in range(n):
        for j in range(i + 1):
            print(f"{x:>2}", end=' ')
            x += 1
        print()
