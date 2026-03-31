# CLI Inventory Management System

A simple, command-line-based inventory management system written in Python. It uses MySQL for data storage and Matplotlib to visualize current stock levels.

## 📋 Features

* **Add Products:** Enter new products with their initial quantity and price.
* **Update Stock:** Quickly add additional quantity to an existing product.
* **Modify Details:** Edit a product's name, quantity, or price.
* **Delete Products:** Remove items from the inventory entirely.
* **View & Sort:** Display the inventory in the terminal, sorted by ID, Name, Quantity, or Price.
* **Visualize:** Generate a bar graph showing the current quantity of all products in stock.

---

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed on your system:
1. **Python 3.x**
2. **MySQL Server** (running locally on your machine)

You will also need to install the required Python libraries. Open your terminal or command prompt and run:

```bash
pip install mysql-connector-python matplotlib