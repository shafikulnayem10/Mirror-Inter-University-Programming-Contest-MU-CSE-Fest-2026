t = int(input())

for i in range(t):
    n = int(input())

    if n == 2:
        print(1, 2)
    elif n % 2 == 1:
        print((n - 1) // 2, n)
    else:
        print(n // 2 - 1, n - 1)
