a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

result = a * b

if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is zero.")

print("The result of the multiplication is:", result)
