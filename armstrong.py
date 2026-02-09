num = int(input("Enter a numer: "))
temp = num
sum_cubes = 0

while num > 0:
    digit = num % 10
    sum_cubes += digit ** 3
    num //= 10

if temp == sum_cubes:
    print("Armstrong number")
else:
    print("Not an Armstrong number")







