queue = []
while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice operation: "))
    
    if choice == 1 :
        item = int(input("Enter the input: "))
        queue.append(item)
        print("PUshed: ",item)
    elif choice == 2 :
        if queue:
            print("Poped: ",queue.pop(0))
        else:
            print("Queue underflow")
    elif choice == 3:
        if queue:
            print("Peeked: ",queue[0])
        else:
            print("Queue Underflow")
    elif choice == 4 :
        print("Queue", queue)
    elif choice == 5:
        print("Exiting......")
        break
    else:
        print("Invalid Input")
