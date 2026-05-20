tasks = []

while True:
    print("\n1. add task")
    print("2. view tasks")
    print("3. exit")


    choice = input("choose an option: ")

    if choice == "1":
        task = input("enter task: ")
        tasks.append(task)
        print("task added!")

    elif choice == "2":
        print("\ntasks: ")

        for task in tasks:
            print("-",task)

    elif choice == "3":
        print("goodbye!")
        break


    else:
        print("invalid choice")








