from rich.table import Table
from rich.console import Console

Groceries = {}
while True:
    print("1. new grocery")
    print("2. view what you buy")
    print("3. exit")
    choice = input("Choice 1-3:")
    if choice == "1":
        count = int(input("How many did you buy today?:"))
        for i in range(count):
            items = input("What did you buy?:")
            price = int(input("Price:"))
            Groceries[items] = price
        

    elif choice == "2":
        if not Groceries:
            print("No listed")
        table = Table(title="Groceries today")
        table.add_column("No.", justify="right")
        table.add_column("Items")
        table.add_column("Price", justify="right")
        for i, (items,price) in enumerate(Groceries.items(), start=1):
            table.add_row(str(i), items, str(price) )
            table.add_section()
            table.add_row("", "Total:", str(sum(Groceries.values())))
            Console().print(table)
           
    elif choice == "3":
        print("Exit now")
        break
    else:
        print("Invalid choice")