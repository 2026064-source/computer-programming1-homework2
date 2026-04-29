user = int(input("1. Add \n2. Subtract \n3. Multiply \n4. Divide \n5. Quit\nChoice:"))
while True:
    if user == 5:
        break

    a = int(input("1 number:"))
    b = int(input("2 number:"))

    if user == 1:
        print(a+b)
        break
    elif user == 2:
        print(a-b)
        break
    elif user == 3:
        print(a*b)
        break
    elif user == 4:
        print(a/b)
        break