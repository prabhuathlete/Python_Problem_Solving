def digit(num):
    digit = 0
    while(num):
        digit = digit + 1
        num = num//10
    return digit

n = int(input("Enter the number:"))
digits = digit(n)
#print(digits)

temp_digits = digits - 1
asec = n//10**temp_digits

n = n%10**temp_digits
flag = 1
while(n):
    temp_digits = temp_digits - 1
    if asec <= n//10**temp_digits:
        asec = n//10**temp_digits
        flag = flag + 1
    n = n%10**temp_digits
if flag == digits:
    print("The number is ascending order")
else:
    print("The number is not in ascending order")




