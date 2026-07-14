stack = []
while True :
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter user choice: "))

    if choice == 1:
        item = int(input("Enter input: "))
        stack.append(item)
        print("Pushed",item)
    elif choice == 2 :
        if stack:
            print("Poped",stack.pop())
        else:
            print("Stack underflow")
    elif choice == 3 :
        if stack:
            print("Peeked",stack[-1])
        else:
            print("Stack underflow")
    elif choice == 4:
        print("Stack: ",stack)
    elif choice == 5 :
        print("Exiting......")
        break
    else:
        print("Invalid input: ")