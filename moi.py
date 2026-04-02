#Bai1
m = int(input("Nhập m (số hàng): "))
n = int(input("Nhập n (số cột): "))


for i in range(m):
    print("* " * n)


#Bai2

n = int(input("Nhập n: "))

print("Hình 1:")
for i in range(n):
    print("* " * n)

print("\nHình 2:")
for i in range(n):
    print("  " * i + "* " * (n - i))

print("\nHình 3:")
for i in range(n):
    print("* " * (n - i))

print("\nHình 4:")
for i in range(n):
    print("  " * (n - 1 - i) + "* " * (i + 1))

print("\nHình 5:")
for i in range(n):
    print("  " * i + "*")

print("\nHình 6:")
for i in range(n):
    print("* " * (i + 1))

print("\nHình 7:")
for i in range(n):
    print("  " * (n - 1 - i) + "* " * (i + 1))

print("\nHình 8:")
for i in range(n):
    print("  " * i + "* " * (n - i))

print("\nHình 9:")
for i in range(n):
    print("  " * (n - 1 - i) + "*")

print("\nHình 10:")
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

#Bai3

n = int(input("Nhập n: "))


print("\nHình 1:")
for _ in range(n):
    print(( "1 " * n ).strip())


print("\nHình 2:")
for i in range(n):
    for j in range(1, n+1):
        print(j, end=" ")
    print()


print("\nHình 3:")
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()


print("\nHình 4:")
for i in range(1, n+1):
    for j in range(1, n - i + 2):
        print(j, end=" ")
    print()


print("\nHình 5:")
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    for j in range(i-1, 0, -1):
        print(j, end=" ")
    print()


print("\nHình 6:")
for i in range(n, 0, -1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()


print("\nHình 7:")
for i in range(n, 0, -1):
    for j in range(i, n+1):
        print(j, end=" ")
    print()


print("\nHình 8:")
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    for j in range(i-1, 0, -1):
        print(j, end=" ")
    print()


print("\nHình 9:")
for i in range(1, n+1):
    for j in range(1, n+1):
        if j <= n - i + 1:
            print(j, end=" ")
        else:
            print(2 * (n - i + 1) - j, end=" ")  # cần chỉnh lại
    print()