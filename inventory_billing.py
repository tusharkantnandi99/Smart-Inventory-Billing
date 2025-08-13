import mysql.connector
from mysql.connector import Error

# ---- DB CONFIG: CHANGE PASSWORD IF NEEDED ----
DB_CONFIG = dict(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",  # <-- put your MySQL root/user password here
    database="inventory_db"
)

def get_conn():
    return mysql.connector.connect(**DB_CONFIG)

def add_product():
    name = input("Product name: ").strip()
    category = input("Category: ").strip()
    price = float(input("Price: ").strip())
    stock = int(input("Stock qty: ").strip())
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)",
            (name, category, price, stock)
        )
        conn.commit()
        print("✅ Product added.")
    except Error as e:
        print("DB Error:", e)
    finally:
        if conn: conn.close()

def view_products():
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id, name, category, price, stock FROM products ORDER BY id")
        rows = cur.fetchall()
        if not rows:
            print("No products found.")
            return
        print("\nID | Name | Category | Price | Stock")
        print("-"*50)
        for r in rows:
            print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]}")
    except Error as e:
        print("DB Error:", e)
    finally:
        if conn: conn.close()

def create_bill():
    customer = input("Customer name: ").strip()
    try:
        product_id = int(input("Product ID: ").strip())
        qty = int(input("Quantity: ").strip())
    except ValueError:
        print("Invalid number.")
        return

    try:
        conn = get_conn()
        cur = conn.cursor()
        # Check price & stock
        cur.execute("SELECT price, stock, name FROM products WHERE id=%s", (product_id,))
        row = cur.fetchone()
        if not row:
            print("❌ Product not found.")
            return
        price, stock, pname = row
        if qty > stock:
            print(f"❌ Not enough stock. Available: {stock}")
            return

        total = float(price) * qty
        print(f"🧾 {pname} x {qty} @ {price} = Total ₹{total:.2f}")

        # Insert sale & update stock
        cur.execute(
            "INSERT INTO sales (product_id, qty, customer_name) VALUES (%s, %s, %s)",
            (product_id, qty, customer)
        )
        cur.execute("UPDATE products SET stock = stock - %s WHERE id=%s", (qty, product_id))
        conn.commit()
        print("✅ Bill saved and stock updated.")
    except Error as e:
        print("DB Error:", e)
    finally:
        if conn: conn.close()

def view_sales():
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("""            SELECT s.id, p.name, s.qty, s.date, s.customer_name
            FROM sales s
            JOIN products p ON s.product_id = p.id
            ORDER BY s.id
        """
        )
        rows = cur.fetchall()
        if not rows:
            print("No sales yet.")
            return
        print("\nID | Product | Qty | Date | Customer")
        print("-"*70)
        for r in rows:
            print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]}")
    except Error as e:
        print("DB Error:", e)
    finally:
        if conn: conn.close()

def main():
    while True:
        print("\n--- Smart Inventory & Billing ---")
        print("1) Add Product")
        print("2) View Products")
        print("3) Create Bill")
        print("4) View Sales Report")
        print("5) Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            create_bill()
        elif choice == "4":
            view_sales()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()