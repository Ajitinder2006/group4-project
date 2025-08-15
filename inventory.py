
import json
import os

#shortform name to file for opening the inventory 
thefile = "inventory.json"

# loading the inventory to put
def load_inventory():
    if os.path.exists(thefile):
        with open(thefile, "r") as f:
            return json.load(f)
    return []

#to saving the inventory 
def save_inventory(products):
    with open(thefile, "w") as f:
        json.dump(products, f, indent=4)

# to add the product
def add_product(products):
    product_id = input("Enter product ID: ").strip()
    while not product_id:
        print(" Product ID cannot be empty.")
        product_id = input("Enter product ID: ").strip()

    product_name = input("Enter product name: ").strip()
    while not product_name:
        print(" Product name cannot be empty.")
        product_name = input("Enter product name: ").strip()

    categories = ["Electronics", "Clothing", "Home", "Grocery", "Books", "Toys", "Sports", "Beauty", "Automotive", "Others"]
    print("\nAvailable Categories:")
    for idx, cat in enumerate(categories, start=1):
        print(f"{idx}. {cat}")

    category_index = None
    valid_category = False
    while not valid_category:
        try:
            category_index = int(input("Enter category index: "))
            if category_index == 0 or category_index == 11:
                print(" System rejects invalid category (0, 11).")
            elif category_index <= 0 or category_index > len(categories):
                print(" Invalid category index. Please try again.")
            else:
                valid_category = True
        except ValueError:
            print(" Please enter a valid number.")

    quantity = None
    while quantity is None:
        try:
            qty = int(input("Enter quantity: "))
            if qty < 0:
                print(" Quantity cannot be negative.")
            else:
                quantity = qty
        except ValueError:
            print(" Please enter a valid integer.")

        # Validate price
    price = None
    while price is None:
        try:
            p = float(input("Enter price: "))
            price = p
        except ValueError:
            print(" System reject non-numeric price.")


    reorder_level = None
    while reorder_level is None:
        try:
            r = int(input("Enter reorder level: "))
            if r < 0:
                print(" Reorder level cannot be negative.")
            else:
                reorder_level = r
        except ValueError:
            print(" Please enter a valid integer.")

    products.append({
        "id": product_id,
        "name": product_name,
        "category": categories[category_index- 1], # type: ignore
        "quantity": quantity,
        "price": price,
        "reorder_level": reorder_level
    })
    print("\n Product added successfully!")

#Edit Product 
def edit_product(products):
    pid = input("Enter product ID to edit: ").strip()
    for prod in products:
        if prod["id"] == pid:
            new_name = input("Enter new name (leave blank to keep current): ").strip()
            if new_name:
                prod["name"] = new_name
            print(" Product updated.")
            return
    print(" Product not found.")

# Remove Product (TC07, TC08)
def remove_product(products):
    pid = input("Enter product ID to remove: ").strip()
    for prod in products:
        if prod["id"] == pid:
            products.remove(prod)
            print(" Product removed successfully.")
            return
    print(" Product not found.")

# Sell Product (TC03, TC04) 
def sell_product(products):
    pid = input("Enter product ID to sell: ").strip()
    for prod in products:
        if prod["id"] == pid:
            try:
                qty = int(input("Enter quantity to sell: "))
                if qty > prod["quantity"]:
                    print(" Cannot sell more than available stock.")
                    qty = int(input("Enter valid quantity to sell: "))
                if qty <= prod["quantity"]:
                    prod["quantity"] -= qty
                    print(" Sale successful.")
            except ValueError:
                print(" Invalid quantity.")
            return
    print(" Product not found.")

#Restock Product (TC05, TC06) 
def restock_product(products):
    pid = input("Enter product ID to restock: ").strip()
    for prod in products:
        if prod["id"] == pid:
            try:
                qty = int(input("Enter quantity to add: "))
                if qty < 0:
                    print(" Cannot restock with negative number.")
                    qty = int(input("Enter valid quantity to add: "))
                prod["quantity"] += qty
                print(" Restock successful.")
            except ValueError:
                print(" Invalid quantity.")
            return
    print(" Product not found.")

# Search Product (TC09, TC10)
def search_product(products):
    term = input("Enter product name or category: ").strip().lower()
    matches = [p for p in products if term in p["name"].lower() or term in p["category"].lower()]
    if matches:
        for p in matches:
            print(p)
    else:
        print(" No matching products found.")

# Print Each Products
def print_all_products(products):
    if not products:
        print(" No products in inventory.")
    else:
        for p in products:
            print(p)

#Low Stock Report (TC11) 
def low_stock_report(products):
    low_stock = [p for p in products if p["quantity"] < p["reorder_level"]]
    if not low_stock:
        print("No products below reorder level.")
    else:
        for p in low_stock:
            print(p)


#Inventory detail(TC12) 
def inventory_summary(products):
    total_products = len(products)
    total_quantity = sum(p["quantity"] for p in products)
    print(f"Total Products: {total_products}")
    print(f"Total Quantity: {total_quantity}")

#Arranged Category
def list_by_category(products):
    cat = input("Enter category name: ").strip().lower()
    matches = [p for p in products if p["category"].lower() == cat]
    if matches:
        for p in matches:
            print(p)
    else:
        print(" No products found in this category.")
if __name__ == "_main_":
    products = load_inventory()

    while True:
        print("\n--- Inventory Menu ---")
        print("1. Add Product")
        print("2. Edit Product")
        print("3. Remove Product")
        print("4. Sell Product")
        print("5. Restock Product")
        print("6. Search Product")
        print("7. Print All Products")
        print("8. Low Stock Report")
        print("9. Inventory Summary")
        print("10. List by Category")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_product(products)
            save_inventory(products)
        elif choice == "2":
            edit_product(products)
            save_inventory(products)
        elif choice == "3":
            remove_product(products)
            save_inventory(products)
        elif choice == "4":
            sell_product(products)
            save_inventory(products)
        elif choice == "5":
            restock_product(products)
            save_inventory(products)
        elif choice == "6":
            search_product(products)
        elif choice == "7":
            print_all_products(products)
        elif choice == "8":
            low_stock_report(products)
        elif choice == "9":
            inventory_summary(products)
        elif choice == "10":
            list_by_category(products)
        elif choice == "0":
            save_inventory(products)
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")