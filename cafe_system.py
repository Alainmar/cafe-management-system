# Set up the price for a cappuccino
cappuccino_price = 5
# Ask the user for details
customer_name = input("Enter customer name: ")
ordered_item = input("Enter item name: ")
quantity_input = input("Enter product quantity: ")

# To convert String to Intiger
quantity = int(quantity_input)

# Calculate the bill
total = cappuccino_price * quantity

# Print the receipt
print(f"Customer {customer_name} is buying {quantity} cups of {ordered_item}.")
print(f"Total: ${total_cost:.2f}") # :.2f format command outputs exactly 2 decimal places for currency format (e.g., $10.00)
