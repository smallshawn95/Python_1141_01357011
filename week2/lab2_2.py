n = int(input("請輸入 n:"))
print("請輸入數列:", end='')
x = input().split()
num = [int(i) for i in x]
print("排序前的數列:", end='')
for i in num:
    print(f" {i}", end='')
num.sort()
print("\n排序後的數列:", end='')
for i in num:
    print(f" {i}", end='')
print()
