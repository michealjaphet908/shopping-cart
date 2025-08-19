import csv
import os

CART_FILE = "cart.csv"

def load_cart():
    """Load the cart from the CSV file."""
    cart = []
    if os.path.exists(CART_FILE):
        with open(CART_FILE, mode='r', newline='') as file:
            reader = csv.reader(file)
            cart = [row[0] for row in reader]
    return cart

def save_cart(cart):
    """Save the cart to the CSV file."""
    with open(CART_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        for item in cart:
            writer.writerow([item])

def add_item(cart, item):
    """Add an item to the cart."""
    cart.append(item)
    save_cart(cart)
    print(f"{item} added to cart.")

def remove_item(cart, item):
    """Remove an item from the cart."""
    if item in cart:
        cart.remove(item)
        save_cart(cart)
        print(f"{item} removed from cart.")
    else:
        print("Item not found in cart.")

def empty_cart():
    """Empty the entire cart."""
    open(CART_FILE, 'w').close()
    print("Cart emptied.")

def display_cart(cart):
    """Display the cart contents."""
    if cart:
        print("Cart Items:")
        for item in cart:
            print(f"- {item}")
    else:
        print("Cart is empty.")

if __name__ == "__main__":
    cart = load_cart()
    while True:
        print("\n1. Add item\n2. Remove item\n3. Empty cart\n4. View cart\n5. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            item = input("Enter item name: ")
            add_item(cart, item)
        elif choice == "2":
            item = input("Enter item name to remove: ")
            remove_item(cart, item)
        elif choice == "3":
            empty_cart()
            cart = []
        elif choice == "4":
            display_cart(cart)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")
