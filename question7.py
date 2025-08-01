num = int(input("Enter a number: "))

print("\nFibonacci Series:")
a, b = 0, 1
for i in range(num):
    print(a, end=" ")
    a, b = b, a + b


factorial = 1
for i in range(1, num + 1):
    factorial *= i

print(f"\n\nFactorial of {num} is: {factorial}")
