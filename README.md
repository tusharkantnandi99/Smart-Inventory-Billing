# Smart Inventory & Billing (Python + MySQL)

Menu-based project using only Python and MySQL. Add products, create bills (auto stock update), and view sales.

## Setup
1) Install Python 3.9+ and MySQL Server
2) Install dependency:
```bash
pip install -r requirements.txt
```
3) Create DB & tables:
```bash
mysql -u root -p < inventory_db.sql
```
4) Update DB password in `inventory_billing.py` (DB_CONFIG).

## Run
```bash
python inventory_billing.py
```

## Features
- Add / View products
- Create bill (validates stock, updates inventory, inserts sale)
- View sales report (joined with product names)

## GitHub
Create a new public repo (e.g., `Smart-Inventory-Billing`) and push:
```bash
git init
git add .
git commit -m "Initial commit: Smart Inventory & Billing"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Smart-Inventory-Billing.git
git push -u origin main
```