"""What does a customer pay after a discount? All amounts are in rupees."""

book_price = 250
quantity = 3
discount_percent = 10

subtotal = book_price * quantity
discount = subtotal * discount_percent / 100
total = subtotal - discount

print(f"Books: {quantity} x Rs {book_price}")
print(f"Discount: Rs {discount:.2f}")
print(f"Amount to pay: Rs {total:.2f}")
