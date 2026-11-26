# BRANDORA — Branded Clothing Store

A beginner-friendly shopping website built with Flask, MySQL, HTML, CSS and JavaScript.

## 1. Requirements
- Python 3.10+
- MySQL Server and MySQL Workbench (or MySQL command line)
- VS Code (recommended)

## 2. Create the database
Open MySQL Workbench and run all statements in `schema.sql`.
If you prefer the terminal:
```bash
mysql -u root -p < schema.sql
```
Check the sample product image URLs in `schema.sql`; replace any URL you prefer.

## 3. Install Python packages
Open a terminal in the Brandora folder:
```bash
python -m venv venv
```
Windows:
```bash
venv\\Scripts\\activate
```
macOS/Linux:
```bash
source venv/bin/activate
```
Then:
```bash
pip install -r requirements.txt
```

## 4. Configure MySQL
Set your database password in environment variables before starting the app.

Windows PowerShell:
```powershell
$env:DB_HOST="localhost"
$env:DB_USER="root"
$env:DB_PASSWORD="your_mysql_password"
$env:DB_NAME="brandora_db"
$env:SECRET_KEY="use-a-long-random-secret"
```
macOS/Linux:
```bash
export DB_HOST=localhost
export DB_USER=root
export DB_PASSWORD='your_mysql_password'
export DB_NAME=brandora_db
export SECRET_KEY='use-a-long-random-secret'
```

## 5. Run the website
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Project structure
```text
brandora/
├── app.py
├── schema.sql
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── product.html
│   ├── login.html
│   ├── register.html
│   ├── cart.html
│   └── checkout.html
└── static/
    ├── css/style.css
    └── js/script.js
```

## Important
- Checkout is a demonstration only. It does not collect payment or save a permanent order.
- Product names and brands are sample catalogue entries. Add only products you are authorised to sell.
- Before public deployment, use a strong secret key, disable Flask debug mode, add CSRF protection, validate stock, persist orders, and integrate a trusted payment provider.
