import mysql.connector
import matplotlib.pyplot as plt
import sys

# Connect to MySQL database
try:
    db = mysql.connector.connect(
        host="localhost",
        user=input("Please enter the user name of your MySQL account: "),
        password=input("Please enter the password: "),
        database="inventory"
    )
    print("Successfully connected to the 'inventory' database.")
except mysql.connector.Error as err:
    print(f"Connection Failed: {err}")
    print("Please check your credentials or ensure a database named 'inventory' is present.")
    sys.exit()

# Create a cursor object to execute SQL queries
cursor = db.cursor()

# Create inventory table if it doesn't exist
create_table_query = """
CREATE TABLE IF NOT EXISTS inventory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100),
    quantity INT,
    price FLOAT
)
"""
cursor.execute(create_table_query)
db.commit()

# Function to display menu options
def display_menu():
    print("\n===== Inventory Management System =====")
    print("1. Add a product")
    print("2. Add product quantity")
    print("3. Delete a product")
    print("4. Modify a product")
    print("5. View inventory")
    print("6. Plot graph")
    print("7. Exit")

# Function to add a product
def add_product():
    try:
        name = input("Enter the product name: ")
        quantity = int(input("Enter the quantity: "))
        price = float(input("Enter the price: "))

        add_product_query = """
        INSERT INTO inventory (product_name, quantity, price)
        VALUES (%s, %s, %s)
        """
        cursor.execute(add_product_query, (name, quantity, price))
        db.commit()
        print("Product added successfully!")
    except ValueError:
        print("Invalid input! Quantity must be an integer and price must be a number.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to add quantity to an existing product
def add_quantity():
    try:
        product_id = int(input("Enter the product ID: "))
        quantity = int(input("Enter the quantity to add: "))

        add_quantity_query = """
        UPDATE inventory
        SET quantity = quantity + %s
        WHERE id = %s
        """
        cursor.execute(add_quantity_query, (quantity, product_id))
        db.commit()
        if cursor.rowcount > 0:
            print("Quantity added to the product!")
        else:
            print("Product ID not found.")
    except ValueError:
        print("Invalid input! Please enter valid numbers.")

# Function to delete a product
def delete_product():
    try:
        product_id = int(input("Enter the product ID to delete: "))

        delete_product_query = "DELETE FROM inventory WHERE id = %s"
        cursor.execute(delete_product_query, (product_id,))
        db.commit()
        if cursor.rowcount > 0:
            print("Product deleted successfully!")
        else:
            print("Product ID not found.")
    except ValueError:
        print("Invalid input! Product ID must be a number.")

# Function to modify a product
def modify_product():
    try:
        product_id = int(input("Enter the product ID to modify: "))

        # Check if the product exists
        check_product_query = "SELECT * FROM inventory WHERE id = %s"
        cursor.execute(check_product_query, (product_id,))
        product = cursor.fetchone()

        if product is None:
            print("Product not found!")
            return

        print("\nCurrent Product Details:")
        print("Product ID:", product[0])
        print("Product Name:", product[1])
        print("Quantity:", product[2])
        print("Price:", product[3])

        name = input("Enter the new product name (leave blank to keep current): ")
        quantity_input = input("Enter the new quantity (leave blank to keep current): ")
        price_input = input("Enter the new price (leave blank to keep current): ")

        update_product_query = "UPDATE inventory SET product_name = %s, quantity = %s, price = %s WHERE id = %s"

        # Apply defaults if user left inputs blank
        if name == "":
            name = product[1]
            
        if quantity_input == "":
            quantity = product[2]
        else:
            quantity = int(quantity_input)
            
        if price_input == "":
            price = product[3]
        else:
            price = float(price_input)

        cursor.execute(update_product_query, (name, quantity, price, product_id))
        db.commit()
        print("Product modified successfully!")
    except ValueError:
        print("Invalid input! Ensure quantities and prices are numbers.")

# Function to view inventory
def view_inventory():
    print("\n===== Inventory =====")
    print("1. Sort by ID")
    print("2. Sort by Product Name")
    print("3. Sort by Quantity")
    print("4. Sort by Price")
    print("5. Back to main menu")

    sort_choice = input("Enter your sort choice (1-5): ")

    if sort_choice == "1":
        sort_column = "id"
    elif sort_choice == "2":
        sort_column = "product_name"
    elif sort_choice == "3":
        sort_column = "quantity"
    elif sort_choice == "4":
        sort_column = "price"
    elif sort_choice == "5":
        return
    else:
        print("Invalid choice. Returning to main menu.")
        return

    view_inventory_query = f"SELECT * FROM inventory ORDER BY {sort_column}"
    cursor.execute(view_inventory_query)
    inventory = cursor.fetchall()

    if len(inventory) == 0:
        print("Inventory is empty!")
    else:
        print("======================================================")
        print(f"{'ID':<5} | {'Product Name':<20} | {'Quantity':<10} | {'Price':<10}")
        print("======================================================")
        for product in inventory:
            print(f"{product[0]:<5} | {product[1]:<20} | {product[2]:<10} | {product[3]:<10.2f}")
        print("======================================================")

# Function to plot a graph
def plot_graph():
    view_inventory_query = "SELECT * FROM inventory ORDER BY id"
    cursor.execute(view_inventory_query)
    inventory = cursor.fetchall()

    if len(inventory) == 0:
        print("Inventory is empty! Nothing to plot.")
    else:
        products = [product[1] for product in inventory]
        quantities = [product[2] for product in inventory]

        plt.figure(figsize=(10, 6))
        plt.bar(products, quantities, color='skyblue')
        plt.xlabel("Product Name")
        plt.ylabel("Quantity in Stock")
        plt.title("Current Inventory Levels")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout() # Ensures labels don't get cut off
        plt.show()

# Main program loop
while True:
    display_menu()
    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        add_product()
    elif choice == "2":
        add_quantity()
    elif choice == "3":
        delete_product()
    elif choice == "4":
        modify_product()
    elif choice == "5":
        view_inventory()
    elif choice == "6":
        plot_graph()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")

# Close the database connection safely when exiting
if db.is_connected():
    cursor.close()
    db.close()
    print("Database connection closed.")