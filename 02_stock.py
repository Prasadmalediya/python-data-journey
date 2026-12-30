"""Which orders can we fill without letting stock go below zero?"""


def sell(stock, title, quantity):
    if title not in stock:
        return "Unknown title"
    if quantity <= 0:
        return "Invalid quantity"
    if quantity > stock[title]:
        return "Not enough copies"

    stock[title] -= quantity
    return "Sold"


if __name__ == "__main__":
    stock = {"Poetry": 5, "Mystery": 3}
    orders = [("Poetry", 2), ("Mystery", 4), ("Poetry", 3), ("Art", 1)]

    for title, quantity in orders:
        result = sell(stock, title, quantity)
        print(title, quantity, "->", result)

    print("Copies left:", stock)
