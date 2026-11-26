import os
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-secret-key")

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "@Trileshvr8127"),
        database=os.getenv("DB_NAME", "brandora_db")
    )

@app.context_processor
def inject_cart_count():
    cart = session.get("cart", {})
    return {"cart_count": sum(cart.values())}

@app.route("/")
def home():
    category = request.args.get("category", "")
    search = request.args.get("q", "").strip()
    db = get_db()
    cursor = db.cursor(dictionary=True)
    sql = "SELECT * FROM products WHERE 1=1"
    values = []
    if category:
        sql += " AND category = %s"
        values.append(category)
    if search:
        sql += " AND (name LIKE %s OR brand LIKE %s)"
        values.extend([f"%{search}%", f"%{search}%"])
    sql += " ORDER BY id DESC"
    cursor.execute(sql, tuple(values))
    products = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template("index.html", products=products, selected_category=category, search=search)

@app.route("/product/<int:product_id>")
def product_detail(product_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
    product = cursor.fetchone()
    cursor.close()
    db.close()
    if not product:
        flash("Product not found.", "error")
        return redirect(url_for("home"))
    return render_template("product.html", product=product)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter all details. Password must be at least 6 characters.", "error")
            return render_template("register.html")
        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (%s, %s, %s)",
                (name, email, generate_password_hash(password))
            )
            db.commit()
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except mysql.connector.IntegrityError:
            flash("This email is already registered.", "error")
        finally:
            cursor.close()
            db.close()
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        db.close()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            flash("Welcome back!", "success")
            return redirect(url_for("home"))
        flash("Incorrect email or password.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user_id", None)
    session.pop("user_name", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))

@app.route("/cart")
def cart():
    cart_items = []
    total = 0
    cart_data = session.get("cart", {})
    if cart_data:
        ids = [int(pid) for pid in cart_data.keys()]
        placeholders = ", ".join(["%s"] * len(ids))
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute(f"SELECT * FROM products WHERE id IN ({placeholders})", tuple(ids))
        for product in cursor.fetchall():
            quantity = cart_data.get(str(product["id"]), 0)
            product["quantity"] = quantity
            product["subtotal"] = float(product["price"]) * quantity
            total += product["subtotal"]
            cart_items.append(product)
        cursor.close()
        db.close()
    return render_template("cart.html", cart_items=cart_items, total=total)

@app.route("/cart/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id FROM products WHERE id = %s", (product_id,))
    exists = cursor.fetchone()
    cursor.close()
    db.close()
    if not exists:
        flash("Product not found.", "error")
        return redirect(url_for("home"))
    cart_data = session.get("cart", {})
    key = str(product_id)
    cart_data[key] = cart_data.get(key, 0) + 1
    session["cart"] = cart_data
    flash("Added to your bag.", "success")
    return redirect(request.referrer or url_for("home"))

@app.route("/cart/remove/<int:product_id>", methods=["POST"])
def remove_from_cart(product_id):
    cart_data = session.get("cart", {})
    cart_data.pop(str(product_id), None)
    session["cart"] = cart_data
    flash("Item removed from bag.", "success")
    return redirect(url_for("cart"))

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if not session.get("user_id"):
        flash("Please log in before checkout.", "error")
        return redirect(url_for("login"))
    if request.method == "POST":
        if not session.get("cart"):
            flash("Your bag is empty.", "error")
            return redirect(url_for("cart"))
        address = request.form.get("address", "").strip()
        if not address:
            flash("Please enter your delivery address.", "error")
            return render_template("checkout.html")
        # Demo checkout: real payment gateway and order persistence are not configured.
        session["cart"] = {}
        flash("Demo order placed successfully! No payment was collected.", "success")
        return redirect(url_for("home"))
    return render_template("checkout.html")

if __name__ == "__main__":
    app.run(debug=True)
