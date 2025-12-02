a = int(input("Number 1 :"))
b = int(input("Number 2 :"))
operation = int(input("Operation to perform: (1-10)"))


if operation == 1:
    print("addition: ")
    c = a + b
    print(c)

elif operation == 2:
    print("Substration: ")
    c = a - b
    print(c)
elif operation == 3:
    print("Multiplication: ")
    c = a / b
    print(c)
elif operation == 4:
    print("Division: ")
    c = a * b
    print(c)
elif operation == 5:
    print("Modulus: ")
    c = a % b
    print(c)
elif operation == 6:
    print("Power: ")
    c = a ** b
    print(c)
elif operation == 7:
    print("percentage")
    c = (a/b) * 100
    print("%")  
    print(c)
elif operation == 8:
    print("Sqaure root: ")
    c = a ** 1/2
    print(c)
elif operation == 9:
    print("Factorial: ")
    n = int(input("n: "))
    fact = 1
    for i in range (1,n) :
        fact = fact * i
elif operation == 10:
    print("floor division: ")
    c =  a // b
    print(c)
else:
    print("Invalid input")