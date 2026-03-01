first = input("Enter first number: ")
operator = input("Enter operator (+, -, *, /, %): ")
second = input("Enter second number: ")

if operator == '+':
    result = int(first) + int(second)
elif operator == '-':
    result = int(first) - int(second)
elif operator == '*':
    result = int(first) * int(second)   
elif operator == '/':
    result = int(first) / int(second)
elif operator == '%':
    result = int(first) % int(second)
else:
    result = "Invalid operator"
print("The result is:", result)