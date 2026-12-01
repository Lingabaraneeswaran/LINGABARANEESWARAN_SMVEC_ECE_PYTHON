a = int(input("Enter first positive integer: "))
b = int(input("Enter second positive integer: "))

x = a
y = b

while y != 0:
    r = x % y
    x = y
    y = r

gcd = x

if gcd == 1 and a > 0 and b > 0:
    print("The numbers are co-prime")
else:
    print("The numbers are not co-prime")
