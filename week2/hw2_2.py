num = []
while True:
    try:
        x = int(input("請輸入一個數:"))
        num.append(x)
        num.sort()
        if len(num) % 2:
            print(num[len(num) // 2])
        else:
            print((num[len(num) // 2 - 1] + num[len(num) // 2]) // 2)
    except:
        break
