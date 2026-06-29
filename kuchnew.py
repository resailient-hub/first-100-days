

print("choose your operation?")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Power")

choice = input("Enter choice (1/2/3/4/5): ")


def add():
    z = int(input("1st no "))
    y = int(input("2nd no "))
    return z + y
def sub():
    z = int(input("1st no"))
    y = int(input("2nd no"))
    return z - y
def mul():
    z = int(input("1st no"))
    y = int(input("2nd no"))
    return z * y
def div():
    z = int(input("1st no"))
    y = int(input("2nd no"))
    return z / y
def pow():
    z = int(input("1st no"))
    y = int(input("2nd no"))
    return z ** y

if choice == '1':
    print(add())
elif choice == '2':
    input(sub())
elif choice == '3':
     input(mul())
elif choice == '4':
    input(div())
elif choice == '5':
    input(pow())