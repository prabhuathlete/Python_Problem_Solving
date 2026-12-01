'''
n = int(input("Enter the number:"))

for i in range(n):
    for j in range(n):
        if i == j or i>=j:
            print("*", end = "")
        else:
            print(" ", end = "")
    print()


n = int(input("Enter the number:"))

for i in range(n):
    for j in range(n):
        if i + j >= n - 1:
            print("*", end = "")
        else:
            print(" ", end = "")
    print()

n = int(input("Enter the number:"))
for i in range(n):
    for j in range(n):
        if i + j<= n - 1:
            print("*", end = "")
        else:
            print(" ", end = "")
    print()

n = int(input("Enter the number:"))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1 or i == j or i +j == n - 1:
            print("*", end = "")
        else:
            print(" ", end = "")
    print()

n = int(input("Enter the number:"))
number = n - 1
for i in range(n):
    for j in range(n*2 - 1):
        if i + j >= n - 1 and i + j <= number:
            print("*", end = "")
        else:
            print(" ", end = "")
    number = number + 2
    print()


n = int(input("Enter the number:"))

for i in range(n):
    for j in range(n*2 - 1):
        if i <= j and i +j <=n*2 - 2:
            print("*", end = "")
        else:
            print(" ", end = "")
    print()

n = int(input("Enter the number:"))
number1 = n - 1
number2 = n - 1

for i in range(n*2 - 1):
    for j in range(n*2 - 1):
        if i <= n -1:
            if i + j >= n - 1 and i + j <= number1:
                print("*", end = "")
            else:
                print(" ", end = "")
        else:
            if i + j >= number2 and i + j<=number1:
                print("*", end = "")
            else:
                print(" ", end = "")
        
    print()
    if i < n - 1:
        number1 = number1 + 2
    else:
        number1 = number1
        number2 = number2 + 2

n = int(input("Enter the number:"))

for i in range(n):
    for j in range(n):
        if i == n//2 and i!=j or j == n//2 and i!=j:
            print("*", end = "") 
        elif i == j and i + j == (n - 1):
            print("@", end = "")
        else:
            print(" ", end = "")
    print()
'''
n = int(input("Enter the number:"))

for i in range(n*2 - 1):
    for j in range(n*2 - 1):
        if i >=j and i +j <= n*2 - 2:
            print("* ", end = "")
        else:
            print(" ", end = "")
    print()

n = int(input("Enter the number:"))
number = n - 1
for i in range(n*2-1):
    for j in range(n*2-1):
        if i <=n-1:
            if i +j <= n-1:
                print("* ", end = "")
            else:
                print(" ", end = "")
        else:
            if i + j <= number:
                print("* ", end = "")
            else:
                print(" ", end = "")
    print()
    if i >= n - 1:
        number = number + 2



