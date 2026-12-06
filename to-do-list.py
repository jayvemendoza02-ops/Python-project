task = []
while True:
    print("To-do-list")
    print("1. Add task ")
    print ("2. view task")
    print ("3 exit ")

    choice = input("1-3:")
    if choice == "1":
        title = input("enter your task:")
        task.append(f"task:{title}")
        print("task added")

    elif choice == '2':
        if not task:
            print("no task added")
        else:
            print("\n+-----+------------------------------+")
            print("| No. | Task                         |")
            print("+-----+------------------------------+")
            for i, t in enumerate(task, start=1):
                print(f"| {i:<3} | {t:<28} |")
            print("+-----+------------------------------+")

    elif choice == "3":
        print("Exit")
        break
    else:
        print("Invalid choice")
