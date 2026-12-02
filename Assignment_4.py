def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")
    return amount


def sell(stock, flavour, amount):
    left = stock[flavour]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[flavour] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'flavour: amount'")
    flavour_part, amount_part = line.split(":")
    flavour = flavour_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, flavour, amount)
    return (flavour, amount)


stock = {"vanilla": 8, "chocolate": 6, "mango": 5, "strawberry": 7}
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        flavour, amount = handle_line(stock, sale)
        sold[flavour] = sold.get(flavour, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown flavour {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for flavour, cups in sold.items():
        print(f"  {flavour}: {cups}")

    best_flavour = None
    best_cups = -1
    for flavour, cups in sold.items():
        if cups > best_cups:
            best_cups = cups
            best_flavour = flavour
    print(f"Best seller: {best_flavour} ({best_cups} cups)")

out_of_stock = [flavour for flavour, left in stock.items() if left == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")