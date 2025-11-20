import sqlite3
import csv

cart = {}


with sqlite3.connect("products.db") as conn:
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL
    )
    """)


#products insertion

    products = [
        #  Electronics
        (1, "CPU", "Electronics", 55000, 10),
        (2, "Monitor", "Electronics", 18000, 15),
        (3, "Keyboard", "Electronics", 1200, 50),
        (4, "Mouse", "Electronics", 800, 60),
        (5, "Motherboard", "Electronics", 22000, 8),
        (6, "RAM 8GB", "Electronics", 3500, 30),
        (7, "SSD 512GB", "Electronics", 5000, 25),
        (8, "GPU RTX 4060", "Electronics", 45000, 12),
        (9, "Power Supply", "Electronics", 4000, 20),
        (10, "Webcam", "Electronics", 2500, 25),
        (11, "Router", "Electronics", 3000, 40),
        (12, "Bluetooth Speaker", "Electronics", 2200, 35),
        (13, "Smartphone", "Electronics", 28000, 20),
        (14, "Tablet", "Electronics", 18000, 15),
        (15, "Smartwatch", "Electronics", 7000, 18),
        (16, "Printer", "Electronics", 12000, 10),
        (17, "Scanner", "Electronics", 8000, 8),
        (18, "External HDD", "Electronics", 6500, 22),
        (19, "Pendrive 64GB", "Electronics", 900, 40),
        (20, "Camera", "Electronics", 30000, 9),
        (21, "Tripod", "Electronics", 1500, 30),
        (22, "Microphone", "Electronics", 3500, 18),
        (23, "VR Headset", "Electronics", 25000, 5),
        (24, "Drone", "Electronics", 55000, 6),
        (25, "Game Console", "Electronics", 40000, 7),

        #  Fashion
        (26, "T-Shirt", "Fashion", 799, 60),
        (27, "Jeans", "Fashion", 1800, 40),
        (28, "Jacket", "Fashion", 3500, 25),
        (29, "Shirt", "Fashion", 1200, 50),
        (30, "Skirt", "Fashion", 1000, 30),
        (31, "Shoes", "Fashion", 2200, 45),
        (32, "Socks", "Fashion", 250, 80),
        (33, "Cap", "Fashion", 500, 50),
        (34, "Sweater", "Fashion", 2500, 20),
        (35, "Belt", "Fashion", 700, 40),
        (36, "Blazer", "Fashion", 4000, 10),
        (37, "Watch", "Fashion", 3500, 25),
        (38, "Necklace", "Fashion", 2500, 15),
        (39, "Earrings", "Fashion", 700, 60),
        (40, "Handbag", "Fashion", 1800, 25),
        (41, "Wallet", "Fashion", 900, 35),
        (42, "Scarf", "Fashion", 600, 40),
        (43, "Saree", "Fashion", 3500, 15),
        (44, "Kurta", "Fashion", 1500, 25),
        (45, "Sandal", "Fashion", 1800, 30),
        (46, "Suit", "Fashion", 5000, 12),
        (47, "Tie", "Fashion", 450, 50),
        (48, "Gloves", "Fashion", 800, 35),
        (49, "Shorts", "Fashion", 1000, 30),
        (50, "Hat", "Fashion", 550, 40),

        #  Accessories
        (51, "Headphones", "Accessories", 1500, 25),
        (52, "Charger", "Accessories", 1000, 50),
        (53, "Power Bank", "Accessories", 1800, 35),
        (54, "USB Cable", "Accessories", 300, 70),
        (55, "Phone Case", "Accessories", 250, 60),
        (56, "Screen Guard", "Accessories", 150, 100),
        (57, "Smart Ring", "Accessories", 5000, 10),
        (58, "Keychain", "Accessories", 200, 90),
        (59, "Sunglasses", "Accessories", 1200, 30),
        (60, "Backpack", "Accessories", 2500, 25),
        (61, "Watch Strap", "Accessories", 500, 40),
        (62, "Laptop Bag", "Accessories", 2800, 20),
        (63, "Camera Lens Cap", "Accessories", 300, 50),
        (64, "Tripod Mount", "Accessories", 450, 30),
        (65, "Bluetooth Adapter", "Accessories", 900, 25),
        (66, "HDMI Cable", "Accessories", 400, 60),
        (67, "Extension Cord", "Accessories", 750, 35),
        (68, "Portable Fan", "Accessories", 850, 40),
        (69, "Pen Drive 32GB", "Accessories", 700, 55),
        (70, "Memory Card 64GB", "Accessories", 950, 45),
        (71, "Earbuds", "Accessories", 2200, 25),
        (72, "Wireless Mouse", "Accessories", 1200, 30),
        (73, "Stylus Pen", "Accessories", 1300, 20),
        (74, "Selfie Stick", "Accessories", 600, 35),
        (75, "Tablet Stand", "Accessories", 1100, 22),

        #  Home Appliances
        (76, "Refrigerator", "Home Appliances", 42000, 8),
        (77, "Washing Machine", "Home Appliances", 38000, 10),
        (78, "Microwave Oven", "Home Appliances", 12000, 15),
        (79, "Mixer Grinder", "Home Appliances", 4500, 30),
        (80, "Iron Box", "Home Appliances", 2500, 25),
        (81, "Air Conditioner", "Home Appliances", 55000, 6),
        (82, "Vacuum Cleaner", "Home Appliances", 7500, 15),
        (83, "Water Purifier", "Home Appliances", 12000, 20),
        (84, "Ceiling Fan", "Home Appliances", 2800, 30),
        (85, "Induction Stove", "Home Appliances", 3500, 25),
        (86, "Toaster", "Home Appliances", 2200, 20),
        (87, "Juicer", "Home Appliances", 4000, 18),
        (88, "Air Fryer", "Home Appliances", 9000, 10),
        (89, "Dishwasher", "Home Appliances", 58000, 4),
        (90, "Room Heater", "Home Appliances", 4500, 15),
        (91, "Electric Kettle", "Home Appliances", 1800, 30),
        (92, "Hair Dryer", "Home Appliances", 2000, 40),
        (93, "Steam Iron", "Home Appliances", 3500, 25),
        (94, "Coffee Maker", "Home Appliances", 8000, 12),
        (95, "Blender", "Home Appliances", 2500, 25),
        (96, "Chimney", "Home Appliances", 14000, 8),
        (97, "Waffle Maker", "Home Appliances", 5000, 15),
        (98, "Oven Toaster", "Home Appliances", 6000, 18),
        (99, "Rice Cooker", "Home Appliances", 4000, 20),
        (100, "Hand Mixer", "Home Appliances", 2000, 35),
    ]




    cur.executemany("""
    INSERT OR IGNORE INTO products (id, name, category, price, stock)
    VALUES (?, ?, ?, ?, ?)
    """, products)



    conn.commit()

#FUNCTIONS TO DISPLAY PRODUCTS
    
def show_all_products():
    with sqlite3.connect("products.db") as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM products")
        products = cur.fetchall()

        if products:
            print("\n ALL AVAILABLE PRODUCTS\n" + "-" * 70)
            print(f"{'ID':<5}{'NAME':<25}{'CATEGORY':<20}{'PRICE (₹)':<12}{'STOCK':<8}")
            print("-" * 70)
            for p in products:
                print(f"{p[0]:<5}{p[1]:<25}{p[2]:<20}{p[3]:<12.2f}{p[4]:<8}")
        else:
            print(" No products found!")


#FUNCTION TO SHOW PRODUCTS BY CATEGORY


def show_products_by_category():
    with sqlite3.connect("products.db") as conn:
        cur = conn.cursor()
        cur.execute("SELECT DISTINCT category FROM products")
        categories = [row[0] for row in cur.fetchall()]

        print("\n AVAILABLE CATEGORIES")
        for i, cat in enumerate(categories, start=1):
            print(f"{i}. {cat}")

        try:
            choice = int(input("\nEnter the category number to view products: "))
            if 1 <= choice <= len(categories):
                selected_category = categories[choice - 1]
                cur.execute("SELECT * FROM products WHERE category = ?", (selected_category,))
                products = cur.fetchall()

                print(f"\nPRODUCTS IN '{selected_category}' CATEGORY\n" + "-" * 70)
                print(f"{'ID':<5}{'NAME':<25}{'CATEGORY':<20}{'PRICE (₹)':<12}{'STOCK':<8}")
                print("-" * 70)
                for p in products:
                    print(f"{p[0]:<5}{p[1]:<25}{p[2]:<20}{p[3]:<12.2f}{p[4]:<8}")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")


# CREATE ORDERS DATABASE


with sqlite3.connect("orders.db") as conn:
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        name TEXT,
        quantity INTEGER,
        price REAL,
        total REAL,
        order_date TEXT
    )
    """)


#ADD TO CART FUNCTIONALITY

def add_to_cart():
    with sqlite3.connect("products.db") as conn:
        cur = conn.cursor()

        product_id = input("Enter Product ID: ")

        cur.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        product = cur.fetchone()

        if not product:
            print("Product not found!")
            return

        qty = int(input("Enter quantity: "))

        if product_id in cart:
            cart[product_id]["quantity"] += qty
        else:
            cart[product_id] = {
                "name": product[1],
                "category": product[2],
                "price": product[3],
                "quantity": qty
            }

        print(f"Added {qty} x {product[1]} to cart.")

#FUNCTION TO REMOVE ITEM FROM CART

def remove_from_cart():
    if not cart:
        print("Cart is empty!")
        return

    pid = input("Enter Product ID to remove: ")

    if pid in cart:
        del cart[pid]
        print("Item removed.")
    else:
        print("Item not found.")

#FUNCTION TO UPDATE ITEM QUANTITY IN CART

def update_cart_item():
    if not cart:
        print("Cart empty!")
        return

    pid = input("Enter Product ID to update: ")

    if pid in cart:
        qty = int(input("Enter new quantity: "))
        cart[pid]["quantity"] = qty
        print("Quantity updated.")
    else:
        print("Not found in cart.")

#FUNCTION TO SHOW CART SUMMARY WITH DISCOUNTS



def show_cart_summary():
    if not cart:
        print("Cart empty!")
        return

    print("\nCART SUMMARY\n" + "-" * 60)
    print(f"{'ID':<5}{'NAME':<25}{'PRICE':<10}{'QTY':<5}{'TOTAL':<10}")
    print("-" * 60)

    total = 0
    for pid, item in cart.items():
        item_total = item["price"] * item["quantity"]
        total += item_total

        print(f"{pid:<5}{item['name']:<25}₹{item['price']:<9.2f}{item['quantity']:<5}₹{item_total:<10.2f}")

    print("-" * 60)

    total_items = sum(i["quantity"] for i in cart.values())
    if total_items > 5:
        discount = 0.20 * total
        total -= discount
        print(f"20% Bulk Discount: -₹{discount:.2f}")

    print(f"TOTAL PAYABLE: ₹{total:.2f}")

#FUNCTION TO PLACE ORDER AND UPDATE STOCK

import datetime

def place_order():
    if not cart:
        print("\nCart is empty. Add items before checkout.")
        return

    print("\nProcessing your order...")

    order_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Connect to both databases
    with sqlite3.connect("orders.db") as order_conn, sqlite3.connect("products.db") as product_conn:

        order_cur = order_conn.cursor()
        product_cur = product_conn.cursor()

        for pid, item in cart.items():
            qty = item["quantity"]
            price = item["price"]
            total = qty * price

            # Insert into orders table
            order_cur.execute("""
                INSERT INTO orders (product_id, name, quantity, price, total, order_date)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (pid, item["name"], qty, price, total, order_date))

            # Reduce stock in products table
            product_cur.execute("""
                UPDATE products 
                SET stock = stock - ?
                WHERE id = ?
            """, (qty, pid))

        # Save all changes
        order_conn.commit()
        product_conn.commit()

    print("\n Order placed successfully!")
    print(" Order saved in orders.db")
    print(" Stock updated in products.db")

    cart.clear()

# FUNCTION TO ADD NEW PRODUCT TO PRODUCTS DATABASE

def add_new_product():
    print("\nADD NEW PRODUCT\n" + "-"*30)

    try:
        product_id = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        category = input("Enter Category: ")
        price = float(input("Enter Price (₹): "))
        stock = int(input("Enter Stock Quantity: "))

        with sqlite3.connect("products.db") as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO products (id, name, category, price, stock)
                VALUES (?, ?, ?, ?, ?)
            """, (product_id, name, category, price, stock))

            conn.commit()

        print("\nProduct added successfully!")

    except ValueError:
        print("Invalid input! Please enter correct values.")
    except sqlite3.IntegrityError:
        print("Product ID already exists!")


# FUNCTION TO UPDATE EXISTING PRODUCT DETAILS
def update_product():
    print("\nUPDATE PRODUCT DETAILS\n" + "-"*35)

    product_id = input("Enter Product ID to update: ")

    with sqlite3.connect("products.db") as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        product = cur.fetchone()

        if not product:
            print("Product not found!")
            return

        print(f"\nCurrent Details → Name: {product[1]}, Price: ₹{product[3]}, Stock: {product[4]}")

        new_price = input("Enter new price (leave blank to skip): ")
        new_stock = input("Enter new stock (leave blank to skip): ")

        # Update only what admin entered
        if new_price:
            cur.execute("UPDATE products SET price = ? WHERE id = ?", (new_price, product_id))

        if new_stock:
            cur.execute("UPDATE products SET stock = ? WHERE id = ?", (new_stock, product_id))

        conn.commit()

        print("\nProduct updated successfully!")

# FUNCTION TO DELETE A PRODUCT FROM PRODUCTS DATABASE

def delete_product():
    print("\nDELETE PRODUCT\n" + "-"*25)

    product_id = input("Enter Product ID to delete: ")

    with sqlite3.connect("products.db") as conn:
        cur = conn.cursor()

        cur.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        product = cur.fetchone()

        if not product:
            print("Product not found!")
            return

        confirm = input(f"Are you sure you want to delete '{product[1]}'? (y/n): ")

        if confirm.lower() == "y":
            cur.execute("DELETE FROM products WHERE id = ?", (product_id,))
            conn.commit()
            print("Product deleted successfully.")
        else:
            print("Delete cancelled.")

# FUNCTION TO GENERATE TOTAL SALES REPORT
def generate_total_sales_report():
    print("\nGenerating Total Sales Report...")

    with sqlite3.connect("orders.db") as conn:
        cur = conn.cursor()
        cur.execute("SELECT SUM(total) FROM orders")
        total_sales = cur.fetchone()[0]

    with open("total_sales_report.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Total Sales (₹)"])
        writer.writerow([total_sales])

    print("total_sales_report.csv created successfully!")

# FUNCTION TO GENERATE MOST SOLD PRODUCT REPORT

def generate_most_sold_product_report():
    print("\nGenerating Most Sold Product Report...")

    with sqlite3.connect("orders.db") as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT name, SUM(quantity) AS total_qty
            FROM orders
            GROUP BY name
            ORDER BY total_qty DESC
            LIMIT 1
        """)
        result = cur.fetchone()

    with open("most_sold_product_report.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Product Name", "Total Quantity Sold"])
        if result:
            writer.writerow(result)

    print("most_sold_product_report.csv created successfully!")


# FUNCTION TO GENERATE REMAINING STOCK REPORT

def generate_remaining_stock_report():
    print("\nGenerating Remaining Stock Report...")

    with sqlite3.connect("products.db") as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, name, category, stock FROM products")
        products = cur.fetchall()

    with open("remaining_stock_report.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Product ID", "Name", "Category", "Remaining Stock"])
        writer.writerows(products)

    print("remaining_stock_report.csv created successfully!")



# REPORT MENU FUNCTIONALITY

def report_menu():
    while True:
        print("\n===== REPORT MENU =====")
        print("1. Total Sales Report")
        print("2. Most Sold Product Report")
        print("3. Remaining Stock Report")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_total_sales_report()
        elif choice == "2":
            generate_most_sold_product_report()
        elif choice == "3":
            generate_remaining_stock_report()
        elif choice == "4":
            break
        else:
            print("Invalid choice! Try again.")

# ADMIN MENU FUNCTIONALITY

def admin_menu():
    while True:
        print("\n===== ADMIN MENU =====")
        print("1. Add New Product")
        print("2. Update Product (Price/Stock)")
        print("3. Delete Product")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_new_product()
        elif choice == "2":
            update_product()
        elif choice == "3":
            delete_product()
        elif choice == "4":
            break
        else:
            print("Invalid option! Try again.")


# CART MENU FUNCTIONALITY

def cart_menu():
    while True:
        print("\n===== CART MENU =====")
        print("1. Add Item to Cart")
        print("2. Remove Item from Cart")
        print("3. Update Item Quantity")
        print("4. View Cart Summary")
        print("5. Checkout and Place Order")
        print("6. Exit Cart")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_to_cart()
        elif choice == "2":
            remove_from_cart()
        elif choice == "3":
            update_cart_item()
        elif choice == "4":
            show_cart_summary()
        elif choice == "5":
            place_order()
        elif choice == "6":
            break
        else:
            print("Invalid option! Try again.")



#MAIN FUNCTION TO RUN THE E-COMMERCE SYSTEM

def main():
    print("\nWELCOME TO E-COMMERCE SYSTEM")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Show All Products")
        print("2. Show Products by Category")
        print("3. Cart Menu")
        print("4. Admin Menu")
        print("5. Reports Menu")
        print("6. Exit")


        choice = input("Enter your choice: ")

        if choice == "1":
            show_all_products()
        elif choice == "2":
            show_products_by_category()
        elif choice == "3":
            cart_menu()
        elif choice == "5":
            report_menu()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
